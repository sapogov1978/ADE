"""Декларативные представления плана. Шаблон не выполняет код."""

import json
import re
import shutil
import subprocess
import tempfile
import tomllib
from hashlib import sha256
from html import escape, unescape
from pathlib import Path

import teams

from . import publication_style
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


def e(value):
    return escape(str(value))


def visual(row):
    html = ""
    if "flow" in row:
        html += '<ol class="flow">' + "".join(f"<li>{e(step)}</li>" for step in row["flow"]) + "</ol>"
    if "chart" in row:
        data = row["chart"]
        maximum = max(map(amount, data["values"].values())) or 1
        if data["unit"] == "%":
            maximum = max(maximum, amount(100))
        html += "<figure>"
        for label, value in data["values"].items():
            width = 100 * amount(value) / maximum
            html += (
                f'<div class="measure"><span>{e(label)}</span><strong>{e(value)} {e(data["unit"])}</strong></div>'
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
    if not row.get("sources"):
        return ""
    body = '<footer class="sources">'
    for src in row["sources"]:
        ref = e(src["ref"])
        label = e(src["title"])
        link = f'<a href="{ref}">{label}</a>' if ref.startswith("https://") else label + " · " + ref
        body += f"<p><small>{link} · {e(src['locator'])}</small></p>"
    return body + "</footer>"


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


def budget_summary(unit, total, limit):
    return cards([
        ("Смета", f"{total} {unit}"),
        ("Лимит", f"{display(limit)} {unit}"),
        ("Остаётся", f"{display(limit - amount(total))} {unit}"),
    ])


def budget_html(row):
    result = "<h2>Смета</h2>"
    for unit, total in row["totals"].items():
        limit = amount(row["limits"][unit])
        planned = amount(total)
        percent = (100 * planned / limit) if limit else 0
        result += budget_summary(unit, total, limit)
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
    layout = publication_style.SLIDES if slides else publication_style.REPORT
    style = publication_style.COMMON + layout + publication_style.NARROW
    result = (
        f'<!doctype html><html lang="{e(language or "ru")}"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        "<meta http-equiv=\"Content-Security-Policy\" content=\"default-src 'none';style-src 'unsafe-inline'\">"
        f'<title>{e(title)}</title><style>{style}</style><body style="--accent:{spec["accent"]}">'
    )
    rings = "".join(f'<circle r="{radius}"/>' for radius in range(5, 101, 5))
    cover = (
        '<div class="cover"><div class="art" aria-hidden="true">'
        '<svg viewBox="-101 -101 202 202"><circle cx="20" cy="-20" r="100" fill="#25515b"/>'
        f'<g fill="none" stroke="#85e9d5" stroke-width="0.55">{rings}</g></svg></div>'
        f'<p>{e(spec["title"])}</p><h1>{e(title)}</h1><p>{e(spec["audience"])}</p></div>'
    )
    if not slides:
        labels = {
            "problem": "Описание проблемы",
            "budget": "Смета",
            "tasks": "План работ",
            "cashflow": "Денежный поток",
            "periods": "Исходные данные",
        }
        for key, value in blocks:
            if key == "budget":
                for unit, total in value["totals"].items():
                    cover += budget_summary(unit, total, amount(value["limits"][unit]))
                break
        cover += "<nav>"
        for i, (key, value) in enumerate(blocks, 1):
            label = value["title"] if key == "chapter" else labels[key]
            cover += f'<a href="#part-{i}"><b>{i:02}</b>{e(label)}</a>'
        cover += "</nav>"
    pages = [cover] + [block_html(key, value) for key, value in blocks]
    for index, page in enumerate(pages):
        marker = f"{index:02} / {len(blocks):02}" if index else ""
        result += (
            f'<section id="part-{index}"><header><span>JEBIGA &nbsp; / &nbsp; {e(version)}</span>'
            f"<span>{marker}</span></header>{page}</section>"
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
    return dict(result, number=number, edition=doc["edition"], name=spec["name"], access=spec["access"])


def inspect(task, doc, spec, record, number):
    """Сверить выпуск с действующей редакцией. Оставить журнал без изменений."""
    if not doc or record["edition"] != doc["edition"]:
        raise ValueError("Выпуск относится к другой редакции плана.")
    if not spec or spec != record["template"] or spec["access"] != record["access"]:
        raise ValueError("Шаблон изменился или недоступен. Соберите документ повторно.")
    project(doc, spec)
    suffix = Path(record["path"]).suffix
    filename = f"{number:03}-{spec['name']}-v{doc['edition']}{suffix}"
    if suffix not in (".pdf", ".html") or record["path"] != "publications/" + filename:
        raise ValueError("Путь к файлу не соответствует номеру выпуска.")
    target = teams.checked(teams.checked(task / "publications") / filename)
    if not target.is_file() or sha256(target.read_bytes()).hexdigest() != record["sha256"]:
        raise ValueError("Файл выпуска отсутствует или изменён.")
    return dict(number=number, **{key: record[key] for key in ("edition", "name", "access", "path", "sha256")})


def review(state, work, issue):
    """Проверить, что рецензент сверял именно этот выпуск по всем методикам задания."""
    state.select(text(work, "work", IDENT))
    peer = state.req.profile.get("review_work")
    if not peer or not state.req.profile.get("methods"):
        raise ValueError("Укажите задание автора с методиками и независимой проверкой.")
    evidence = state.method_evidence(work, peer)
    for name in evidence:
        report = json.loads(teams.read_file(state.task, f"method-results/{work}/{name}.json"))
        for step in report["steps"]:
            if step["quote"] == issue["sha256"] and json.loads(teams.read_file(state.task, step["file"])) == issue:
                break
        else:
            raise ValueError(f"В отчёте {name} нет подтверждения проверки этого выпуска.")
    return dict(work=work, review_work=peer, methods=sorted(evidence))
