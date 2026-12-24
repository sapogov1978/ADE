"""Сверка открытых источников методик. Загруженное содержимое служит только для анализа."""

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone, timedelta
from difflib import unified_diff
from hashlib import sha256
from html.parser import HTMLParser
from http.client import HTTPException
from ipaddress import ip_address
import json
import socket
from urllib.parse import urlsplit
from urllib.error import URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

import runtime
from teams import checked
from . import practice

LIMIT = 16 * 1024 * 1024
HIDDEN = {"script", "style", "noscript", "svg", "nav", "footer", "form", "template"}


class Document(HTMLParser):
    def __init__(self):
        super().__init__()
        self.depth = 0
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag in HIDDEN:
            self.depth += 1

    def handle_endtag(self, tag):
        if tag in HIDDEN:
            self.depth = max(0, self.depth - 1)

    def handle_data(self, data):
        if not self.depth and data.strip():
            self.parts.append(" ".join(data.split()))


def public(url):
    target = urlsplit(practice.link(url))
    if target.port not in (None, 443) or "\\" in target.netloc:
        raise ValueError("Для проверки нужен открытый адрес HTTPS.")
    addresses = socket.getaddrinfo(target.hostname, 443, type=socket.SOCK_STREAM)
    if not addresses or any(not ip_address(item[4][0]).is_global for item in addresses):
        raise ValueError("Источник должен иметь публичный адрес.")


class Redirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        old = urlsplit(req.full_url).hostname
        if old != "doi.org" and old != urlsplit(newurl).hostname:
            raise ValueError("Изменился сайт издателя. Сверьте новый адрес.")
        public(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def download(url):
    public(url)
    request = Request(url, headers={"User-Agent": "JEBIGA/1.0 source-monitor",
                                    "Accept": "text/html, application/pdf, application/xhtml+xml"})
    with build_opener(Redirect()).open(request, timeout=10) as response:
        if response.status != 200:
            raise ValueError(f"HTTP {response.status}")
        raw = response.read(LIMIT + 1)
        if len(raw) > LIMIT:
            raise ValueError("Документ превышает 16 МиБ.")
        if raw.startswith(b"%PDF-"):
            return sha256(raw).hexdigest(), None
        if response.headers.get_content_type() not in ("text/html", "application/xhtml+xml"):
            raise ValueError("Ожидается HTML или PDF.")
        doc = Document()
        doc.feed(raw.decode(response.headers.get_content_charset() or "utf-8", errors="replace"))
        doc.close()
        body = " ".join(doc.parts).casefold()
        if len(body) < 500:
            raise ValueError("Недостаточно текста для сверки.")
        return sha256(body.encode()).hexdigest(), doc.parts


def read(folder, name, default=None):
    file = checked(checked(folder) / name)
    return json.loads(file.read_text(encoding="utf-8")) if file.exists() else default


def links(library):
    urls = {}
    for name, item in sorted(library.items()):
        for url in [item["source"], *(r["url"] for r in item["practice"]["references"])]:
            urls.setdefault(url, []).append(name)
    return urls


def excerpt(folder, checksum):
    if not checksum or len(checksum) != 64 or any(c not in "0123456789abcdef" for c in checksum):
        return None
    parts = read(folder / "texts", checksum + ".json")
    if parts and sha256(" ".join(parts).casefold().encode()).hexdigest() != checksum:
        raise ValueError("Изменена сохранённая копия источника.")
    return parts


def changes(folder, before, after):
    old, new = excerpt(folder, before), excerpt(folder, after)
    if not old or not new or len(old) + len(new) > 30000:
        return None
    lines, length = [], 0
    for line in unified_diff(old, new, n=1, lineterm=""):
        length += len(line) + 1
        if length > 24000:
            return None
        lines.append(line)
    return "\n".join(lines) or None


def watch(library, folder, fetch=download, *, force=True, now=None, anchors=None):
    urls = links(library)
    checked(folder).mkdir(parents=True, exist_ok=True)
    baseline = read(folder, "baseline.json", {})
    for name, entry in (anchors or {}).items():
        if name in library and entry["url"] == library[name]["source"]:
            baseline.setdefault(entry["url"], entry["digest"])
    previous = read(folder, "report.json", {})
    now = now or datetime.now(timezone.utc)

    def inspect(url):
        prior = previous.get(url, {})
        old = baseline.get(url)
        if not force and prior.get("checked"):
            age = now - datetime.fromisoformat(prior["checked"])
            interval = 1 if prior["status"] == "unavailable" else 7
            if timedelta(0) <= age < timedelta(days=interval):
                return dict(prior, methods=urls[url])
        row = dict(methods=urls[url], checked=now.isoformat(timespec="seconds"), baseline=old)
        try:
            try:
                value = fetch(url)
            except (URLError, TimeoutError) as error:
                if not isinstance(getattr(error, "reason", error), TimeoutError):
                    raise
                value = fetch(url)
            checksum, body = value if isinstance(value, tuple) else (value, None)
        except (OSError, ValueError, HTTPException, LookupError) as error:
            pending = prior.get("pending") or prior.get("digest")
            return dict(row, status="unavailable", error=str(error)[:160], pending=pending)
        if body:
            if sha256(" ".join(body).casefold().encode()).hexdigest() != checksum:
                raise ValueError("Проверьте контрольную сумму текста источника.")
            texts = checked(folder / "texts")
            texts.mkdir(exist_ok=True)
            runtime.save(texts / (checksum + ".json"), body)
        status = "first" if not old else "same" if old == checksum else "changed"
        return dict(row, status=status, digest=checksum)

    with ThreadPoolExecutor(max_workers=5) as pool:
        report = dict(zip(urls, pool.map(inspect, urls)))
    for url, row in report.items():
        if row["status"] == "first":
            baseline.setdefault(url, row["digest"])
    runtime.save(folder / "baseline.json", baseline)
    runtime.save(folder / "report.json", report)
    return report
