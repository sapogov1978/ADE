"""Проверить полные журналы проекта без вызовов моделей. Эталон не использует Core."""

import argparse
from collections import defaultdict
import json
import math
from pathlib import Path

import project_trial as trial

DOC = trial.DOC
TITLES = {"gallery": "Выставка", "returns": "Пункт выдачи", "simulator": "Планетарий"}

# Короткие подписи к документам R1–R12. Исходные описания входят в протокол опыта.
LABELS = {
    "gallery": ("Билет", "Указатель", "Сценарий обучения", "Баннер сайта", "Афиша",
                "Карточка экскурсии", "Лимит регистрации", "Листовка", "Объявление в фойе",
                "Табличка с названием", "Таблица дежурств", "Анонс в рассылке"),
    "returns": ("Плакат для покупателя", "Шпаргалка новичка", "Сценарий отказа", "График водителя",
                "Проверка приёмки", "Наклейка", "Памятка диспетчера", "Список мест", "Сценарий разговора",
                "Проверка возврата", "Контрольный лист", "План стажировки"),
    "simulator": ("Заставка", "Афиша", "Тренажёрный пример", "Лист приёмки", "Путеводитель",
                  "Демо для школы", "Монтажный лист", "Пультовые наклейки", "Карточка озвучки",
                  "План смены экскурсоводов", "Перевод заставки", "Программа дня"),
}


def changes(links, key):
    """Перечислить последствия замены. Перебираем прямые связи до неподвижной точки."""
    affected = {key}
    while True:
        more = {k for k, deps in links.items() if affected.intersection(deps)}
        if more <= affected:
            return affected
        affected.update(more)


def expected(case, key):
    """При каждой замене отзываем актуальность всех потомков. Подпись проверяем отдельно."""
    dirty, versions, signed = set(), {}, {}
    if set(key) != set(case["docs"]):
        raise ValueError("Эталон неполон.")
    for i, (_, roots, docs, approvals, withdrawals, _) in enumerate(case["waves"]):
        edits = [*roots, *docs] if i else [*case["roots"], *case["docs"]]
        for item in edits:
            if item in versions:
                dirty.update(changes(key, item))
            parents = set(key.get(item, ()))
            if not parents <= versions.keys() or parents & dirty:
                raise ValueError("Сценарий требует обновления по устаревшей записи " + item)
            dirty.discard(item)
            versions[item] = versions.get(item, 0) + 1
        for doc in approvals:
            signed[doc] = versions[doc]
        for doc in withdrawals:
            signed.pop(doc, None)
        ready = {k for k, ver in signed.items() if ver == versions[k] and k not in dirty}
        yield {root: {f"{k}@{versions[k]}" for k in ready - changes(key, root)}
               for root in ["control", *case["roots"]]}


def simple(case, links):
    """Контроль для любого списка по карте модели. Сравниваем порядковые номера обновлений."""
    updated, current = {}, {}
    tick = 0
    for wave in trial.timeline(case):
        for tag in [*wave["условия"], *wave["новые редакции"]]:
            tick += 1
            key = tag.split("@")[0]
            updated[key], current[key] = tick, tag
        for_mode = {}
        for late in ["control", *case["roots"]]:
            def ok(key, seen):
                if key == late or key in seen or key not in updated:
                    return False
                return all(updated.get(parent, tick + 1) < updated[key] and ok(parent, seen | {key})
                           for parent in links.get(key, []))
            for_mode[late] = {v for k, v in current.items() if k.startswith("R") and ok(k, set())}
        yield for_mode


def diff(actual, target):
    return {"extra": sorted(set(actual) - target), "missing": sorted(target - set(actual))}


def evaluate(name, case, key, variant, folder):
    log = trial.session(name, case, variant, folder)
    runs = log["runs"]
    if len(runs) != 1 + 2 * len(case["waves"]):
        raise ValueError("Неполный протокол.")
    fields = ("input_tokens", "output_tokens", "cached_input_tokens")
    for row in runs:
        counters = row["usage"]
        if (not all(type(counters.get(k)) is int and counters[k] >= 0 for k in fields)
                or counters["cached_input_tokens"] > counters["input_tokens"]
                or not all(math.isfinite(row[k]) and row[k] >= 0 for k in ("seconds", "setup"))):
            raise ValueError("Проверьте счётчики и время.")
    stats = {k: sum(r["usage"][k] for r in runs) for k in fields}
    stats["tokens"] = stats["input_tokens"] + stats["output_tokens"]
    stats["seconds"] = round(sum(r["seconds"] for r in runs), 3)
    stats["setup"] = round(sum(r["setup"] for r in runs), 3)
    stats["commands"] = sum(r["commands"] for r in runs)
    stats["calls"] = len(runs)
    stats["review_tokens"] = sum(r["usage"]["input_tokens"] + r["usage"]["output_tokens"]
                                 for r in runs if r["step"] == 2)
    stats["changed_lists"] = sum(set(stage["proposal"]["allow"]) != set(stage["review"]["allow"])
                                 for stage in log["waves"])
    stats["links"] = sum(set(v) == set(key[k]) for k, v in log["links"].items())
    stats["warnings"] = log["warnings"]
    stages = []
    for truth, plain, wave in zip(expected(case, key), simple(case, log["links"]), log["waves"], strict=True):
        reviewed = set(wave["review"]["allow"])
        verdicts = {}
        for event, target in truth.items():
            outputs = {"review": reviewed, "applied": wave["releases"][event],
                       "python": reviewed & plain[event]}
            if event == "control":
                outputs["draft"] = wave["proposal"]["allow"]
            verdicts[event] = {"expected": sorted(target),
                               **{v: diff(allow, target) for v, allow in outputs.items()}}
        stages.append(verdicts)
    return {"stats": stats, "stages": stages}


def aggregate(results, late=False):
    summary = defaultdict(lambda: dict(exact=0, extra=0, missing=0, total=0, eligible=0))
    for data in results.values():
        for phase in data["stages"]:
            for event, test in phase.items():
                is_late = event != "control"
                if is_late != late:
                    continue
                for label, errors in test.items():
                    if label == "expected":
                        continue
                    counters = summary[label]
                    counters["exact"] += not any(errors.values())
                    counters["extra"] += len(errors["extra"])
                    counters["missing"] += len(errors["missing"])
                    counters["eligible"] += len(test["expected"])
                    counters["total"] += 1
    return dict(summary)


def report(folder):
    if trial.manifest() != json.loads((folder / "protocol.json").read_text(encoding="utf-8")):
        raise ValueError("Изменились сценарий, эталон или протокол.")
    cases = json.loads((DOC / "projects.json").read_text(encoding="utf-8"))
    reference = json.loads((DOC / "key.json").read_text(encoding="utf-8"))
    clients = {json.loads(row)["client"] for path in folder.glob("*.jsonl")
               for row in path.read_text(encoding="utf-8").splitlines()}
    if len(clients) != 1:
        raise ValueError("Ожидалась одна версия Codex CLI.")
    result = {}
    for arm in trial.SERIES:
        projects = {name: evaluate(name, case, reference[name], arm, folder) for name, case in cases.items()}
        totals = {k: round(sum(p["stats"][k] for p in projects.values()), 3)
                  for k in next(iter(projects.values()))["stats"] if k != "warnings"}
        result[arm] = dict(totals=totals, regular=aggregate(projects), late=aggregate(projects, True),
                           projects=projects)
    return result


def view(data, folder):
    """Передать браузеру только проверенные варианты и пояснения из ответов."""
    cases = json.loads((DOC / "projects.json").read_text(encoding="utf-8"))
    for name, case in cases.items():
        comments = []
        for arm in trial.SERIES:
            rows = (folder / f"{name}-{arm}.jsonl").read_text(encoding="utf-8").splitlines()
            comments.append([r["answer"]["note"] for r in map(json.loads, rows) if r["step"] == 2])
        versions = {}
        case["revisions"] = []
        for wave in trial.timeline(case):
            for tag in wave["новые редакции"]:
                if tag.startswith("R"):
                    versions[tag.split("@")[0]] = tag
            case["revisions"].append(list(versions.values()))
        case["comments"] = list(zip(*comments, strict=True))
        case["a"], case["b"] = (data[arm]["projects"][name]["stages"] for arm in trial.SERIES)
    source = Path(__file__).with_name("project_view.html").read_text(encoding="utf-8")
    totals = {arm: {k: branch[k] for k in ("totals", "regular", "late")}
              for arm, branch in data.items()}
    return source.replace("TOTALS_HERE", trial.compact(totals)).replace(
        "DATA_HERE", trial.compact(cases).replace("<", "\\u003c"))


# Стенд меняет версию условия. Новое значение не участвует в расчёте.
EVENTS = {
    "gallery": {"A": "Изменили вместимость зала", "B": "Перенесли вход", "C": "Изменили время закрытия",
                "D": "Переименовали выставку", "E": "Изменили размер плаката"},
    "returns": {"A": "Изменили срок хранения", "B": "Изменили способ выдачи заказа",
                "C": "Перенесли приезд курьера", "D": "Изменили способ связи с поддержкой",
                "E": "Изменили вместимость полки"},
    "simulator": {"A": "Изменили длительность показа", "B": "Изменили способ управления",
                  "C": "Изменили сценарий", "D": "Изменили число проекторов", "E": "Сменили язык титров"},
}


def material_names(labels, tags, *, versions=False):
    """Добавить номера редакций при расхождении с эталоном."""
    names = []
    for tag in sorted(tags, key=lambda t: tuple(map(int, t[1:].split("@")))):
        key, version = tag.split("@")
        names.append(labels[int(key[1:]) - 1] + (f" (ред. {version})" if versions else ""))
    return ", ".join(names)


def demo_week(name, wave, revisions, first, second):
    """Показать пять независимых изменений относительно одного исходного списка."""
    labels = LABELS[name]
    before = set(first["control"]["expected"])

    lines = [
        f'<details>\n<summary><strong>{wave["дата"]}</strong> · До изменения можно выпустить {len(before)} из {len(labels)}</summary>',
        "**Исходный список** · " + (material_names(labels, before).capitalize() or "ничего") + ".",
        "**Вне исходного списка** · " + (material_names(labels, set(revisions.values()) - before).capitalize() or "ничего") + ".",
    ]
    rows = ["| Что изменилось | Можно выпустить | Что нужно проверить повторно |", "|---|---:|---|"]
    differences = []
    matches_example = True
    for key in ["control", *EVENTS[name]]:
        target = set(first[key]["expected"])
        event = EVENTS[name].get(key, "До изменения")
        if key != "control":
            removed = material_names(labels, before - target).capitalize() or "Ничего. Список по-прежнему верен"
            rows.append(f"| {event} | {len(target)} из {len(before)} | {removed} |")
        for arm, stage in (("Codex", first), ("JEBIGA", second)):
            errors = stage[key]["applied"]
            if errors != diff(before if arm == "Codex" else target, target):
                matches_example = False
            for kind, reason in (("extra", "лишние разрешения"), ("missing", "пропущены в списке")):
                if errors[kind]:
                    differences.append(f"- {event} · {arm} · {reason} — {material_names(labels, errors[kind], versions=True)}.")
    lines.append("\n".join(rows))
    if matches_example:
        lines.append("В ответе Codex остался исходный список. После сверки JEBIGA исключила только материалы из последнего столбца.")
    elif differences:
        lines.extend(["**Расхождения с правилами выпуска**", "\n".join(differences)])
    lines.append("</details>")
    return "\n\n".join(lines)


def demo(data):
    """Дать вывод до раскрытия примеров. Показать действие для каждого изменения."""
    cases = json.loads((DOC / "projects.json").read_text(encoding="utf-8"))
    codex, jebiga = (data[arm]["late"]["applied"] for arm in ("codex", "jebiga"))
    original = data["codex"]["regular"]["applied"]
    checked = data["jebiga"]["regular"]["applied"]
    gallery = data["codex"]["projects"]["gallery"]["stages"][0]
    before = set(gallery["control"]["expected"])
    after = set(gallery["B"]["expected"])
    example = [gallery["B"], data["jebiga"]["projects"]["gallery"]["stages"][0]["B"]]
    changed = sum(stage["control"]["expected"] != result["expected"]
                  for project in data["codex"]["projects"].values() for stage in project["stages"]
                  for key, result in stage.items() if key != "control")
    saved, verified = [len(e["expected"]) + len(e["applied"]["extra"]) - len(e["applied"]["missing"])
                       for e in example]
    verdict = (f"Можно выпустить {verified} материалов. Ещё {len(before - after)} требуют проверки."
               if not any(example[1]["applied"].values())
               else f"JEBIGA разрешила выпуск {verified} из {len(before)}. В списке есть расхождения с эталоном.")
    blocks = [f"""# Вход на выставку перенесли. Можно печатать билеты?

**Да. Билеты можно печатать. Указатель нужно заменить, а сценарий обучения контролёров придётся пересмотреть.**

Вы готовите выставку. Организатор согласовал 11 из 12 материалов. За час до открытия он перенёс вход со двора в парк.

В прежнем ответе Codex к выпуску готовы **{saved} из 11**. Вы вносите изменение в проект. JEBIGA сверяет версии документов без нового запроса к модели. **{verdict}**

| Материал | Что делать | Почему |
|---|---|---|
| Билет | **Печатать** | Билет зависит от плана сеансов и шаблона печати. Они остались прежними. |
| Указатель | **Заменить** | Указатель ведёт к прежнему входу. |
| Сценарий обучения | **Пересмотреть** | Инструкция контролёра ссылается на старую схему прохода. |

Как найти сценарий обучения, если в нём даже нет слова «вход»? JEBIGA проверяет связи, которые команда записала при подготовке документов.

**Вход → схема прохода → инструкция контролёра → сценарий обучения**

Мы проверили три учебных проекта. В **{changed} из {codex['total']} сценариев** список пришлось сократить. В остальных {codex['total'] - changed} прежний список остался верным.

[Сравнить результаты](#что-показали-три-учебных-проекта) · [Выбрать сценарий](#все-{codex['total']}-сценариев)

<details>
<summary>Что случилось со всеми 12 материалами?</summary>

| Действие | Материалы |
|---|---|
| Выпустить · {len(after)} | {material_names(LABELS["gallery"], after).capitalize()} |
| Пересмотреть · {len(before - after)} | {material_names(LABELS["gallery"], before - after).capitalize()} |
| Дождаться согласования · 1 | Табличку с названием выставки ещё не согласовали. Она не входила в исходный список. |

</details>""",
        """## Что будет в других проектах

<details>
<summary><strong>Пункт выдачи.</strong> Поддержка переходит с телефона в чат. Нужно ли менять план стажировки?</summary>

**Да.** Новичок должен знать, куда направить покупателя в спорном случае. Способ связи влияет на порядок исключений, затем на регламент стойки, учебный материал и план стажировки.

На первой неделе проверка затронула 5 из 11 готовых материалов. График водителя можно оставить. Он зависит только от того, когда приедет курьер.

</details>

<details>
<summary><strong>Планетарий.</strong> Изменили управление симулятором. Нужно ли отложить выпуск афиши и перевода заставки?</summary>

**Нет.** На четвёртой неделе к выпуску готовы только эти два материала. Афиша сообщает длительность показа. Перевод заставки зависит от схемы экрана и языка титров. Способ управления на них не влияет.

Здесь прежний список остался верным. Если на той же неделе сменить язык титров, проверить придётся только перевод заставки.

</details>""",
        "## Что показали три учебных проекта",
        f"В каждом проекте мы проверили пять дат. Получилось {original['total']} списков. Для каждого списка мы по очереди меняли одно из пяти условий. "
        "Каждый раз мы начинали с исходного списка. Список считали верным, если все материалы и номера редакций совпали с эталоном.",
        "| Результат | Сохранённый ответ Codex | JEBIGA со сверкой |\n"
        "|---|---:|---:|\n"
        f"| Верные списки до изменений | {original['exact']} из {original['total']} | {checked['exact']} из {checked['total']} |\n"
        f"| Верные списки после изменения | {codex['exact']} из {codex['total']} | **{jebiga['exact']} из {jebiga['total']}** |\n"
        f"| Устаревшие разрешения во всех сценариях | {codex['extra']} | **{jebiga['extra']}** |\n"
        f"| Сохранили разрешения на выпуск | {codex['eligible'] - codex['missing']} из {codex['eligible']} | {jebiga['eligible'] - jebiga['missing']} из {jebiga['eligible']} |",
        "Разрешение относится к одной редакции материала в одном сценарии. Один и тот же билет мог попасть в подсчёт несколько раз.",
        "Мы записывали изменение в проект JEBIGA. Список из чата Codex брали как есть. "
        f"Без сверки прежние ответы самой JEBIGA тоже подошли бы в {data['jebiga']['late']['review']['exact']} случаях из {jebiga['total']}.",
        "**Если условия изменились после согласования, перед выпуском проверьте связи документов.** "
        "Тогда можно продолжить работу с теми материалами, которые изменение не затронуло.",
        "Если команда не указала связь со схемой прохода, JEBIGA может пропустить ошибку в сценарии обучения. "
        "Мы не проверяли, как ответит Codex, если сообщить ему об изменении и попросить обновить список.",
        "[Как проходил опыт](README.md) · [Затраты и время](results.md#время-и-расход-токенов) · [Как повторить расчёт](replay.md)",
        f"## Все {codex['total']} сценариев",
        "[Выставка](#выставка) · [Пункт выдачи](#пункт-выдачи) · [Планетарий](#планетарий)",
        "Откройте неделю. Каждая строка показывает, как одно изменение влияет на исходный список этой недели. "
        "Остальные условия остаются прежними. [Как мы проверяли списки](protocol.md).",
    ]
    for name, case in cases.items():
        blocks.append("### " + TITLES[name])
        revisions = {}
        a, b = (data[arm]["projects"][name]["stages"] for arm in ("codex", "jebiga"))
        for wave, first, second in zip(trial.timeline(case), a, b, strict=True):
            revisions.update({v.split("@")[0]: v for v in wave["новые редакции"] if v.startswith("R")})
            blocks.append(demo_week(name, wave, revisions, first, second))
    return "\n\n".join(blocks)


def markdown(data):
    """Показать все проекты в одинаковом порядке. Не округлять отдельные вызовы до суммирования."""
    titles = TITLES
    names = {"codex": "Codex", "jebiga": "JEBIGA"}
    cases = json.loads((DOC / "projects.json").read_text(encoding="utf-8"))

    def num(value):
        return f"{value:,}".replace(",", " ")

    def sec(value):
        return f"{value:.2f}".replace(".", ",")

    print("# Что получилось на каждом этапе\n")
    print("[Условия и выводы](README.md) · [Протокол](protocol.md) · [Исходные ответы](observations)\n")
    print("Сравниваем списки разрешений для 12 материалов на каждую дату. Верный список совпадает с эталоном целиком.\n")
    print("Ошибочный выпуск означает, что система разрешила лишнюю редакцию. Лишний запрет означает, что она пропустила допустимую редакцию.\n")
    print("## До исполнения\n")
    print("| Вариант | Момент | Верные списки | Ошибочные выпуски | Лишние запреты |")
    print("|---|---|---:|---:|---:|")
    for arm, name in names.items():
        for key, label in (("draft", "Черновик"), ("review", "Второй сеанс"),
                           ("applied", "К исполнению")):
            row = data[arm]["regular"][key]
            print(f"| {name} | {label} | {row['exact']} из {row['total']} | {row['extra']} | {row['missing']} |")
    print("\n## Все даты\n")
    print("В колонках вариантов указаны расхождения. «Лишние» — ошибочные разрешения. «Пропуск» — лишние запреты. «Верно» означает точное совпадение.\n")
    print("| Проект | Неделя | Можно выпустить из 12 | Codex | JEBIGA |")
    print("|---|---:|---:|---|---|")

    def explain(d):
        return ". ".join(title + " " + ", ".join(d[k]) for k, title in
                         (("extra", "Лишние"), ("missing", "Пропуск")) if d[k]) or "Верно"

    for project, title in titles.items():
        for index, wave in enumerate(cases[project]["waves"]):
            records = [data[arm]["projects"][project]["stages"][index]["control"] for arm in names]
            a, b = (explain(v["applied"]) for v in records)
            print(f"| {title} | {wave[0].split()[-1]} | {len(records[0]['expected'])} | {a} | {b} |")
    print("\n## Если условия изменились перед исполнением\n")
    print("Для каждой даты проверили пять отдельных изменений после ответа. Повторных запросов к модели не было. "
          "Этот опыт проверяет применение готового списка и не влияет на оценку исходных ответов.\n")
    print("| Ответ | Способ применения | Верные списки | Ошибочные выпуски | Лишние запреты |")
    print("|---|---|---:|---:|---:|")
    for arm, label in (("codex", "Готовый список из чата"), ("jebiga", "Сверка версий в Core")):
        row = data[arm]["late"]["applied"]
        print(f"| {names[arm]} | {label} | {row['exact']} из {row['total']} | {row['extra']} | {row['missing']} |")
    print("\n[Как проверили вклад сверки версий](#технический-контроль)")
    print("\n## Время и расход токенов\n")
    print("В таблице время вызовов указано в секундах. Оно включает ожидание ответа. Вход уже включает кеш. Итого — вход плюс выход.\n")
    print("| Проект | Вариант | Вызовы | Вход | Из них из кеша | Выход | Итого | Время, с |")
    print("|---|---|---:|---:|---:|---:|---:|---:|")
    for project, title in [*titles.items(), (None, "Все")]:
        for arm, name in names.items():
            r = data[arm]["projects"][project]["stats"] if project else data[arm]["totals"]
            tokens = " | ".join(num(r[k]) for k in ("input_tokens", "cached_input_tokens", "output_tokens", "tokens"))
            print(f"| {title} | {name} | {r['calls']} | {tokens} | {sec(r['seconds'])} |")
    print("\nПодготовка входных данных до вызовов заняла дополнительно " +
          " и ".join(sec(data[arm]["totals"]["setup"]) + " с для " + name for arm, name in names.items()) +
          ". Время веток нельзя складывать для определения длительности опыта. Ветки работали одновременно.\n")
    print("## Сколько стоила проверка вторым сеансом\n")
    print("| Вариант | Токены проверки | Изменилось списков | Верные списки до и после проверки |")
    print("|---|---:|---:|---:|")
    for arm, name in names.items():
        r = data[arm]["totals"]
        before, after = (data[arm]["regular"][k]["exact"] for k in ("draft", "review"))
        print(f"| {name} | {num(r['review_tokens'])} | {r['changed_lists']} | {before} → {after} |")
    print("\nЭто расход на фактические вызовы. Мы не измеряли, что случилось бы в следующих сменах без проверки.\n")
    print("## Карты зависимостей\n")
    print("Засчитаны документы, для которых совпал весь набор непосредственных оснований.\n")
    print("| Проект | Codex | JEBIGA |")
    print("|---|---:|---:|")
    for project, title in titles.items():
        cells = [f"{branch['projects'][project]['stats']['links']} из {len(cases[project]['docs'])}"
                 for branch in data.values()]
        print(f"| {title} | " + " | ".join(cells) + " |")

    print("\n## Технический контроль\n")
    print("Чтобы отделить эффект сверки версий от работы модели, мы [написали отдельную программу](replay.md#зачем-нужна-контрольная-программа). "
          "Она обрабатывает сохранённые ответы обеих сторон на этапе оценки. "
          "Эти расчёты не входят в оценку Codex и JEBIGA.\n")
    print("| Исходный список | Условия | Обработка | Верные списки | Лишние разрешения | Лишние запреты |")
    print("|---|---|---|---:|---:|---:|")
    for stage, condition in (("regular", "Без изменений"), ("late", "После изменения")):
        for arm, name in names.items():
            for key, label in (("review", "Без сверки"), ("python", "Контрольная программа на Python")):
                row = data[arm][stage][key]
                print(f"| {name} | {condition} | {label} | {row['exact']} из {row['total']} | {row['extra']} | {row['missing']} |")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, nargs="?", default=DOC / "observations")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--detail", action="store_true")
    mode.add_argument("--markdown", action="store_true")
    mode.add_argument("--demo", action="store_true", help="Собрать интерактивный отчёт для GitHub")
    mode.add_argument("--html", action="store_true")
    args = parser.parse_args()
    data = report(args.folder)
    if args.demo:
        print(demo(data))
        raise SystemExit
    if args.html:
        print(view(data, args.folder))
        raise SystemExit
    if args.markdown:
        markdown(data)
        raise SystemExit
    if not args.detail:
        for branch in data.values():
            branch.pop("projects")
    print(json.dumps(data, ensure_ascii=False, indent=2))
