"""Декларативные представления плана. Шаблон не выполняет код."""

import re
import shutil
import subprocess
import tempfile
import tomllib
from hashlib import sha256
from html import escape, unescape
from pathlib import Path

import teams

from .budget import amount, display
from .qualification import IDENT, text


def template(raw, filename):
    spec = tomllib.loads(raw)
    if spec.keys() != {"name", "title", "audience", "access", "layout", "accent", "sections", "request"}:
        raise ValueError("Проверьте поля шаблона " + filename)
    name = teams.field(spec, "name", teams.NAME)
    for key in ("title", "audience"):
        teams.field(spec, key)
    teams.field(spec, "accent", re.compile("#[0-9A-Fa-f]{6}"))
    if filename != name + ".publication" or type(spec["request"]) is not bool:
        raise ValueError("Проверьте имя файла и request.")
    if name not in ("business_plan", "presentation") and not spec["request"]:
        raise ValueError("Для дополнительного документа укажите request = true.")
    if spec["access"] not in ("internal", "public") or spec["layout"] not in ("report", "slides"):
        raise ValueError("Проверьте access и layout.")
    sections = teams.strings(spec, "sections")
    if not sections or {"cashflow", "cashflow?"} <= set(sections):
        raise ValueError("Задайте разделы в sections.")
    for key in sections:
        if key.startswith("chapter:"):
            text(key[8:], "chapter", IDENT)
        elif key not in ("chapters", "problem", "problem?", "tasks", "budget", "cashflow", "cashflow?"):
            raise ValueError("Неизвестный раздел " + key)
        elif spec["access"] == "public" and key != "chapters":
            raise ValueError("Внешний документ может содержать только открытые тексты глав.")
    return spec


def catalog(root, team):
    result = {}

    def register(name, raw):
        entry = template(raw, name)
        if entry["name"] in result:
            raise ValueError("Повторяется шаблон " + name)
        result[entry["name"]] = entry

    for path, raw in team.files.items():
        if path.endswith(".publication"):
            register(Path(path).name, raw)
    folder = teams.checked(root / "extensions")
    for path in sorted(folder.glob("*.publication")):
        register(path.name, teams.read_file(folder, path.name))
    return result


def project(doc, spec):
    """Для внешнего документа копируем только разрешённые поля."""
    public = spec["access"] == "public"
    title = text(doc["outline"].get("public_title" if public else "title"), "title")
    blocks = []
    for key in spec["sections"]:
        if key == "chapters" or key.startswith("chapter:"):
            selected = []
            for row in doc["chapters"]:
                if key != "chapters" and key[8:] != row["part"]["id"]:
                    continue
                if public:
                    if row["review"]["share"] and row["review"]["public_title"] == title:
                        selected.append(row["content"]["public"])
                else:
                    selected.append(
                        dict(
                            row["content"],
                            title=row["part"]["title"],
                            author=row["author"],
                            version=row["version"],
                        )
                    )
            if not selected:
                raise ValueError("Нет согласованного материала для раздела " + key)
            blocks.extend(("chapter", section) for section in selected)
        elif key in ("problem", "problem?"):
            if not doc["outline"]["problem"]:
                if key == "problem?":
                    continue
                raise ValueError("Нет согласованного описания проблемы.")
            blocks.append(("problem", doc["outline"]["problem"]))
        elif key in ("cashflow", "cashflow?"):
            if not doc["cashflow"]:
                if key == "cashflow?":
                    continue
                raise ValueError("Запросите у специалиста денежный поток по периодам.")
            unit, initial = next(iter(doc["totals"].items()))
            basis = next(row["content"] for row in doc["chapters"] if row["content"].get("cashflow"))
            blocks.append(
                (
                    "cashflow",
                    dict(
                        unit=unit,
                        initial=initial,
                        periods=doc["cashflow"],
                        assumptions=basis["assumptions"],
                        sources=basis["sources"],
                    ),
                )
            )
        elif key == "tasks":
            blocks.append((key, doc["tasks"]))
        elif key == "budget":
            blocks.append(
                (key, dict(totals=doc["totals"], limits=doc["outline"]["limits"], tasks=doc["tasks"]))
            )
    if not blocks:
        raise ValueError("Для документа нет согласованных данных.")
    return title, blocks


STYLE = """
@page { size: A4 SIZE; margin: 14mm }
* { box-sizing:border-box; print-color-adjust:exact }
body { margin:0 auto; background:#fff; font: 12pt/1.48 Arial,sans-serif; color:#132e43; overflow-wrap:anywhere }
@media screen { body { max-width:960px; padding:32px } section { margin-bottom:48px } }
section { break-before:page; border-top:5px solid var(--accent); padding:8mm 3mm }
section:first-of-type { break-before:auto }
header { display:flex; justify-content:space-between; gap:1em; font-weight:bold; font-size:10pt;
         letter-spacing:.06em; color:#416074; margin-bottom:12mm }
h1,h2,h3 { line-height:1.15; break-after:avoid }
h1 { font-size:34pt; margin:6mm 0 }
h2 { font-size:24pt; margin:4mm 0 }
h3 { color:var(--accent); margin-bottom:1mm }
p { white-space:pre-wrap; margin:4mm 0 }
small,a { color:#365b6c }
.cover { padding:12mm; color:white; background:#102d43; border-radius:5mm }
.cover p { color:#c9e8e5 }
.flow { display:flex; flex-wrap:wrap; gap:2mm; align-items:center; margin:7mm 0; color:var(--accent) }
.flow span { background:#edf5f4; padding:3mm; border-radius:2mm; color:#133b47; max-width:100% }
.bar { height:5mm; background:#e0eae9; border-radius:1mm; margin:1mm 0 4mm }
.bar b { display:block; background:var(--accent); height:100%; border-radius:1mm }
.cards { display:flex; gap:3mm; margin:7mm 0; break-inside:avoid }
.cards div { flex:1; padding:5mm; background:#e5f2f0; border-radius:3mm; font-size:11pt }
.cards strong { display:block; font-size:18pt; line-height:1.1; margin-top:2mm }
.cards div:first-child { background:#102d43; color:white }
.cash { display:grid; grid-template-columns: 28% 1fr 21%; align-items:center; gap:3mm; padding:2mm 0 }
.cash strong { text-align:right }
.axis { height:6mm; position:relative; background:#e3ebed; border-radius:1mm }
.axis:before { content:""; position:absolute; left:50%; top:-1mm; height:8mm; border-left:1px solid #526b7b }
.axis b { position:absolute; background:var(--accent); height:100% }
.axis b.negative,.bar b.expense { background:#bb542e }
.pair { display:flex; align-items:center; gap:3mm; font-size:11pt }
.pair .bar { flex:1; height:3mm; margin:1mm 0 }
.pair strong { text-align:right; width:25% }
figure,article,.period { break-inside:avoid }
.period { margin:4mm 0 }
figure { margin:7mm 0 }
.cover { position:relative; overflow:hidden; padding:16mm 12mm }
.cover:before, .cover:after { content:""; position:absolute; z-index:0; width:72mm; height:72mm;
    right:-15mm; bottom:-42mm; border:8mm solid #59d4b633; border-radius:50% }
.cover:after { width:45mm; height:45mm; bottom:-28mm; right:-1mm }
.cover h1,.cover p { position:relative; z-index:1 }
nav { margin-top:14mm }
nav a { display:block; font-size:13pt; padding:4mm 0; text-decoration:none; border-bottom:1px solid #cee1e0 }
nav b { color:var(--accent); margin-right:6mm }
figure { padding:6mm; background:#f3f7f8; border-radius:3mm }
figure .bar:last-child { margin-bottom:0 }
.sources { margin-top:10mm; border-top:1px solid #cee1e0; padding-top:2mm }
article { border-left:3px solid var(--accent); padding-left:5mm; margin-top:7mm }
"""


def e(value):
    return escape(str(value))


def visual(row):
    html = ""
    if "flow" in row:
        html += (
            '<div class="flow">' + " → ".join(f"<span>{e(step)}</span>" for step in row["flow"]) + "</div>"
        )
    if "chart" in row:
        data = row["chart"]
        maximum = max(map(amount, data["values"].values())) or 1
        if data["unit"] == "%":
            maximum = max(maximum, amount(100))
        html += "<figure>"
        for label, value in data["values"].items():
            width = 100 * amount(value) / maximum
            html += (
                f"{e(label)} · <strong>{e(value)} {e(data['unit'])}</strong>"
                f'<div class="bar"><b style="width:{width:.2f}%"></b></div>'
            )
        html += "</figure>"
    return html


def chapter_html(row):
    body = f"<h2>{e(row['title'])}</h2>"
    if "author" in row:
        body += f"<small>{e(row['author'])} · v{row['version']}</small>"
    body += f"<p>{e(row['body'])}</p>" + visual(row)
    return body + sources_html(row)


def sources_html(row):
    body = ""
    if row.get("sources"):
        body += '<div class="sources"></div>'
    for src in row.get("sources", []):
        ref = e(src["ref"])
        label = e(src["title"])
        link = f'<a href="{ref}">{label}</a>' if ref.startswith("https://") else label + " · " + ref
        body += f"<p><small>{link} · {e(src['locator'])}</small></p>"
    return body


def problem_html(body):
    """Показать разметку, которую создаёт инструмент интервью. Запретить произвольный HTML."""
    result = "<h2>Описание проблемы</h2>"
    for section in body.split("\n\n"):
        if section.startswith("```mermaid"):
            steps = [unescape(step) for step in re.findall(r'\["([^"]+)"\]', section)]
            if steps:
                result += visual(dict(flow=steps))
                continue
        content = e(section)
        if re.match(r"^#{1,4} ", content):
            result += f"<h3>{content.lstrip('# ')}</h3>"
            continue
        content = re.sub(r"\*\*([^*\n]+)\*\*", r"<b>\1</b>", content)
        content = re.sub(r"\[([^\]\n]+)\]\((https://[^\s)<>]+)\)", r'<a href="\2">\1</a>', content)
        content = re.sub(r"\[([^\]\n]+)\]\(([A-Za-z0-9_./-]+)\)", r"\1 · <small>\2</small>", content)
        result += f"<p>{content}</p>"
    return result


def cards(pairs):
    return (
        '<div class="cards">'
        + "".join(f"<div>{e(label)}<strong>{e(value)}</strong></div>" for label, value in pairs)
        + "</div>"
    )


def percentage(value):
    return f"{value:.1f}".removesuffix(".0").replace(".", ",")


def budget_html(row):
    result = "<h2>Смета</h2>"
    for unit, total in row["totals"].items():
        limit = amount(row["limits"][unit])
        planned = amount(total)
        free = limit - planned
        percent = (100 * planned / limit) if limit else 0
        result += cards(
            [
                ("Смета", f"{total} {unit}"),
                ("Лимит", f"{display(limit)} {unit}"),
                ("Остаётся", f"{display(free)} {unit}"),
            ]
        )
        result += f'<figure>Доля сметы в лимите · <b>{percentage(percent)} %</b><div class="bar"><b style="width:{percent:.3f}%"></b></div></figure>'
        result += "<h3>На что пойдут средства</h3>"
        for job in row["tasks"]:
            value = amount(job["cost"][unit])
            width = 100 * value / planned if planned else 0
            result += (
                f'<div class="period">{e(job["result"])} · <b>{display(value)} {e(unit)}</b>'
                f'<div class="bar"><b style="width:{width:.3f}%"></b></div></div>'
            )
        if planned:
            main = max(row["tasks"], key=lambda job: amount(job["cost"][unit]))
            share = 100 * amount(main["cost"][unit]) / planned
            result += f"<p>Крупнейшая статья расходов — «{e(main['result'])}». На неё приходится {percentage(share)} % сметы.</p>"
    return result


def period_chart(periods, unit):
    maximum = max(amount(row[key]) for row in periods for key in ("income", "expense")) or 1
    body = "<h3>Поступления и расходы по периодам</h3>"
    for line in periods:
        body += f'<div class="period"><b>{e(line["period"])}</b>'
        for field, label in [("income", "Поступления"), ("expense", "Расходы")]:
            value = amount(line[field])
            body += (
                f'<div class="pair">{label}<div class="bar"><b class="{field}" '
                f'style="width:{100 * value / maximum:.3f}%"></b></div><strong>{display(value)} {e(unit)}</strong></div>'
            )
        body += "</div>"
    return body


def cashflow_html(row):
    unit = row["unit"]
    balance = -amount(row["initial"])
    series = [("До начала", balance)]
    recovered = None
    for line in row["periods"]:
        balance += amount(line["income"]) - amount(line["expense"])
        series.append((line["period"], balance))
        if balance >= 0 and recovered is None and series[0][1] < 0:
            recovered = line["period"]
    maximum = max(abs(value) for _, value in series) or 1
    body = f"<h2>Денежный поток</h2><p>{e(row['assumptions'])}</p>"
    body += cards(
        [("Начальные затраты", f"{row['initial']} {unit}"), ("Итог периода", f"{display(balance)} {unit}")]
    )
    if recovered:
        body += f"<p>По расчёту затраты впервые покроются к концу периода «{e(recovered)}».</p>"
    elif balance < 0:
        body += "<p>К концу расчётного периода поступления не покроют все затраты.</p>"
    body += "<h3>Накопленный остаток</h3><figure>"
    for label, value in series:
        width = 50 * abs(value) / maximum
        offset = 50 - width if value < 0 else 50
        kind = "negative" if value < 0 else "positive"
        body += (
            f'<div class="cash"><span>{e(label)}</span><div class="axis">'
            f'<b class="{kind}" style="left:{offset:.3f}%;width:{width:.3f}%"></b></div>'
            f"<strong>{display(value)} {e(unit)}</strong></div>"
        )
    return body + "</figure>" + period_chart(row["periods"], unit) + sources_html(row)


def block_html(key, row):
    if key == "chapter":
        return chapter_html(row)
    if key == "problem":
        return problem_html(row["body"])
    if key == "tasks":
        html = "<h2>План работ</h2>"
        titles = {item["id"]: item["result"] for item in row}
        for index, job in enumerate(row, 1):
            html += f"<article><h3>{index:02} · {e(job['result'])}</h3>"
            for label, value in (
                ("Входные данные", job["inputs"]),
                (
                    "Начало",
                    ", ".join("После приёмки «" + titles.get(key, key) + "»" for key in job["depends"])
                    or "После разрешения заказчика",
                ),
                ("Смета", ", ".join(f"{display(amount(v))} {k}" for k, v in job["cost"].items())),
                ("Приёмка", job["acceptance"]),
                ("Остановить работу", job["stop"]),
            ):
                html += f"<p><b>{label}</b> · {e(value)}</p>"
            html += "</article>"
        return html
    if key == "budget":
        return budget_html(row)
    if key == "periods":
        return f"<p>{e(row['assumptions'])}</p>" + period_chart(row["periods"], row["unit"])
    return cashflow_html(row)


def render(title, blocks, spec, version, language):
    slides = spec["layout"] == "slides"
    style = STYLE.replace("SIZE", "landscape" if slides else "portrait")
    if slides:
        style += """
        body { font-size:18pt }
        h2 { font-size:30pt; letter-spacing:-.02em; margin-bottom:8mm }
        h1 { font-size:43pt; max-width:85% }
        .cover { padding:22mm 15mm; background:linear-gradient(127deg,#102d43 18%,var(--accent)) }
        .flow { margin:13mm 0; font-size:15pt }
        .flow span { padding:5mm }
        figure { padding:7mm; font-size:15pt }
        """
    result = (
        f'<!doctype html><html lang="{e(language or "ru")}"><meta charset="utf-8">'
        "<meta http-equiv=\"Content-Security-Policy\" content=\"default-src 'none';style-src 'unsafe-inline'\">"
        f'<title>{e(title)}</title><style>{style}</style><body style="--accent:{spec["accent"]}">'
    )
    cover = (
        f'<div class="cover"><p>{e(spec["title"])}</p><h1>{e(title)}</h1><p>{e(spec["audience"])}</p></div>'
    )
    if not slides:
        labels = {
            "problem": "Описание проблемы",
            "budget": "Смета",
            "tasks": "План работ",
            "cashflow": "Денежный поток",
            "periods": "Исходные данные",
        }
        cover += "<nav>"
        for i, (key, value) in enumerate(blocks, 1):
            label = value["title"] if key == "chapter" else labels[key]
            cover += f'<a href="#part-{i}"><b>{i:02}</b>{e(label)}</a>'
        cover += "</nav>"
    pages = [cover] + [block_html(key, value) for key, value in blocks]
    for index, page in enumerate(pages):
        result += (
            f'<section id="part-{index}"><header><span>JEBIGA &nbsp; / &nbsp; {e(version)}</span>'
            f"<span>{e(spec['title']) if not index else f'{index:02} / {len(blocks):02}'}</span></header>{page}</section>"
        )
    return result + "</body></html>"


def save(task, name, fmt, title, blocks, spec, version, language):
    folder = teams.checked(task / "publications")
    folder.mkdir(exist_ok=True)
    target = teams.checked(folder / f"{name}.{fmt}")
    with tempfile.TemporaryDirectory(dir=folder) as tmp:
        root = Path(tmp).resolve()
        output = root / ("document." + fmt)
        page = root / "document.html"
        page.write_text(render(title, blocks, spec, version, language), encoding="utf-8")
        if fmt == "pdf":
            chrome = next(
                (
                    shutil.which(p)
                    for p in (
                        "chromium",
                        "chromium-browser",
                        "google-chrome",
                        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                    )
                    if shutil.which(p)
                ),
                None,
            )
            if not chrome:
                raise ValueError("Для PDF установите Chrome или Chromium. Доступен также HTML.")
            try:
                subprocess.run(
                    [
                        chrome,
                        "--headless",
                        "--no-first-run",
                        "--disable-extensions",
                        "--disable-background-networking",
                        "--no-pdf-header-footer",
                        f"--user-data-dir={root / 'profile'}",
                        f"--print-to-pdf={output}",
                        page.as_uri(),
                    ],
                    check=True,
                    timeout=45,
                    capture_output=True,
                )
            except subprocess.SubprocessError as exc:
                raise ValueError("Не удалось собрать PDF. Проверьте Chrome или выберите HTML.") from exc
            if not output.is_file() or not output.read_bytes().startswith(b"%PDF-"):
                raise ValueError("Браузер не создал PDF.")
        checksum = sha256(output.read_bytes()).hexdigest()
        output.replace(target)
    return dict(path=target.relative_to(task).as_posix(), sha256=checksum)


def preview(task, spec, row, fmt):
    blocks = [
        (
            "chapter",
            dict(row["content"], title=row["part"]["title"], author=row["author"], version=row["version"]),
        )
    ]
    if "public" in row["content"]:
        blocks.append(
            (
                "chapter",
                dict(
                    row["content"]["public"],
                    title="Для внешнего показа · "
                    + (spec.get("public_title") or "—")
                    + " / "
                    + row["content"]["public"]["title"],
                ),
            )
        )
    if row["content"].get("tasks"):
        blocks.append(("tasks", row["content"]["tasks"]))
    if row["content"].get("cashflow"):
        blocks.append(
            (
                "periods",
                dict(
                    unit=next(iter(spec["limits"])),
                    periods=row["content"]["cashflow"],
                    assumptions=row["content"]["assumptions"],
                ),
            )
        )
    template = dict(title="Глава для согласования", audience="Заказчик", layout="report", accent="#08776c")
    name = f"chapter-{row['part']['id']}-v{row['version']}"
    return save(task, name, fmt, spec["title"], blocks, template, name, spec["language"])


def publish(task, doc, spec, args, number):
    if spec["request"]:
        text(args.request, "request")
    title, blocks = project(doc, spec)
    version = f"v{doc['edition']}"
    result = save(
        task,
        f"{number:03}-{spec['name']}-{version}",
        args.format,
        title,
        blocks,
        spec,
        version,
        doc["outline"]["language"],
    )
    return dict(result, edition=doc["edition"], name=spec["name"], access=spec["access"])
