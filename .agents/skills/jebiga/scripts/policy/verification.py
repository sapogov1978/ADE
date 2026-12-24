"""Расчёты и протокол независимой проверки конкретной редакции."""

import ast
from fractions import Fraction
import json
from pathlib import Path
import re

import teams
from .employees import Directory
from .qualification import IDENT, digest, proof, text


class Preview(Exception):
    """Команда завершилась до записи. Блокировки освобождает вызывающий код."""


def options(parser):
    parser.add_argument("--prepared-by", help="Автор расчёта, если его не определяет допуск")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--for-review", action="store_true", help="Показать редакцию для проверки без записи")
    mode.add_argument("--review", type=Path, help="Протокол независимого пересчёта JSON")


_GROUPS = re.compile(r"(?<![\d.,])\d{1,3}(?:[ \u00a0\u202f]\d{3})+(?!\d)")
_IDENTIFIERS = re.compile(
    r"https?://[^\s)]+|(?<=\])\([^)\n]*\)|"
    r"(?<!\w)(?!(?:USD|EUR|GBP|RUB|RSD|CNY|CHF|JPY|CAD|AUD|INR)-)[A-Z][A-Z0-9_]+-\d+"
    r"(?!\w|[.,]\d|[ \u00a0\u202f]\d{3}|%)|"
    r"[\u00a7№][ \t]*\d+|(?<!\w)#L?\d+(?!\w)|"
    r"(?i:\b(?:строк[аиу]|lines?)[ \t]+\d+(?:[–-]\d+)?(?=\b[^\]\n]*\]\())"
)


def ungroup(source):
    return _GROUPS.sub(lambda m: "".join(m[0].split()), source)


def calculation(source):
    # Только десятичные литералы. Не исполняем код и не используем двоичные float.
    source = ungroup(text(source, "formula")).translate(str.maketrans("×÷−,", "*/-."))
    if len(source) > 256 or not re.fullmatch(r"[0-9.+*/() \t-]+", source):
        raise ValueError("Допустимы числа, скобки и операции +, -, *, /.")
    def number(node):
        if isinstance(node, ast.Constant):
            literal = ast.get_source_segment(source, node)
            if re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", literal):
                return Fraction(literal)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
            value = number(node.operand)
            return -value if isinstance(node.op, ast.USub) else value
        if isinstance(node, ast.BinOp):
            left, right = number(node.left), number(node.right)
            if isinstance(node.op, ast.Add):
                return left + right
            if isinstance(node.op, ast.Sub):
                return left - right
            if isinstance(node.op, ast.Mult):
                return left * right
            if isinstance(node.op, ast.Div) and right:
                return left / right
        raise ValueError("Недопустимая операция или деление на ноль.")
    try:
        return number(ast.parse(source, mode="eval").body)
    except (SyntaxError, RecursionError) as error:
        raise ValueError("Проверьте запись формулы.") from error


def calculations(rows):
    if not isinstance(rows, list):
        raise ValueError("Для calculations нужен список расчётов.")
    results = {}
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"name", "formula", "value", "unit", "basis"}:
            raise ValueError("Укажите name, formula, value, unit и basis для каждого расчёта.")
        name = text(row["name"], "name", IDENT)
        unit = text(row["unit"], "unit")
        text(row["basis"], "basis")
        value = text(row["value"], "value")
        if name in results or not re.fullmatch(r"-?[0-9]{1,64}(?:\.[0-9]{1,30})?", value):
            raise ValueError("Укажите уникальное имя и точное десятичное значение строкой.")
        if calculation(row["formula"]) != Fraction(value):
            raise ValueError("Результат не совпадает с формулой — " + name)
        results[name] = dict(value=value, unit=unit)
    return results


def quantitative(content):
    content = _IDENTIFIERS.sub(" ", content)
    return bool(re.search(
        r"[\d=%€$£₽×÷±]|\b(?:расход|доход|лимит|смет|бюджет|стоимост|плат[её]ж|финанс|тариф|цен[ауые]|"
        r"прибыл|убыт|сумм|расч[её]т|формул|budget|price|cost|revenue|payment|income|expense|profit|formula)",
        content, re.I))


def numbers(content):
    content = ungroup(_IDENTIFIERS.sub(" ", content))
    return re.findall(r"[-−]?[0-9]+(?:[.,][0-9]+)?%?", content)


def equations(value):
    """Не пропускаем ошибочное или неоднозначное равенство через текстовые поля."""
    if isinstance(value, dict):
        for item in value.values():
            equations(item)
    elif isinstance(value, list):
        for item in value:
            equations(item)
    elif isinstance(value, str):
        for line in value.splitlines():
            if "=" not in line:
                continue
            line = ungroup(_IDENTIFIERS.sub(" ", line))
            line = re.sub(r"(?<=\d)\s*[xх]\s*(?=\d)", "*", line, flags=re.I)
            for match in re.finditer(r"(?<![<>=!])=(?!=)", line):
                left, right = line[:match.start()], line[match.end():]
                if not re.search(r"\d", left) or not re.search(r"\d", right):
                    continue
                lhs = re.search(r"[\d.,()+*/×÷− \t-]+$", left)
                rhs = re.match(r"[\d.,()+*/×÷− \t-]+", right)
                if not lhs or not rhs or not lhs[0].strip() or not rhs[0].strip():
                    raise ValueError("Вынесите равенство в отдельный расчёт с единицей и основанием.")
                a, b = lhs[0].strip().lstrip("., "), rhs[0].strip().rstrip(".,")
                if calculation(a) != calculation(b):
                    raise ValueError("Ошибка в равенстве — " + a + " = " + b)


def confirm(root, args, data, figures, author=None, exclude=()):
    """Сначала проверяем входные данные. Протокол записывает владелец журнала."""
    equations(data)
    if not args.for_review and not args.review:
        raise ValueError("Нужен независимый пересчёт. Получите редакцию через --for-review и приложите --review.")
    if author and args.prepared_by and author != args.prepared_by:
        raise ValueError("Автор расходится с назначением.")
    directory = Directory(root)
    writer = directory.check(text(author or args.prepared_by, "prepared-by", IDENT))
    scope = [args.command, getattr(args, "task", None), args.action]
    revision = digest([str(root.resolve()), scope, writer["digest"], data, figures])
    request = dict(scope=scope, author=writer["agent"], revision=revision, figures=figures)
    if args.for_review:
        raise Preview(request)
    review = json.loads(teams.checked(args.review).read_text(encoding="utf-8"))
    if (not isinstance(review, dict) or set(review) != set(request) | {"reviewer", "evidence", "decision"}
            or review["decision"] != "confirm" or any(digest(review[k]) != digest(v) for k, v in request.items())):
        raise ValueError("Сверьте редакцию, автора и результаты независимого пересчёта.")
    reviewer = text(review["reviewer"], "reviewer", IDENT)
    if reviewer.casefold() in {x.casefold() for x in (writer["agent"], *exclude)}:
        raise ValueError("Нужен другой сотрудник. Автор не может проверить собственный расчёт.")
    checker = directory.check(reviewer)
    if "calculation_review" not in checker["access"]:
        raise ValueError("Проверяющему нужны полномочия calculation_review.")
    text(review["evidence"], "evidence")
    equations(review["evidence"])
    return dict(review, author_profile=writer["digest"], reviewer_profile=checker["digest"])


def document(root, task, args, author, binding):
    """Проверяем выданный результат до передачи руководителю или отдельной приёмки."""
    checksum = proof(task, args.proof)
    try:
        content = teams.read_file(task, args.proof)
    except UnicodeDecodeError:
        # Для двоичного результата независимый просмотр обязателен.
        content = None
    if content is not None:
        directive(content)
        if not (quantitative(content) or args.for_review or args.review):
            return None
    return confirm(root, args, [args.work, binding, args.proof, checksum, content],
                   {"numbers": numbers(content) if content is not None else None}, author)


def directive(value):
    if isinstance(value, str) and re.search(
        r"\b(?:провер(?:ить|ь|ьте|им|ю|яет|ка)|свер(?:ить|ь|ьте|им|ю|ка)|check|verify)\s+"
        r"(?:the\s+)?(?:резерв[а]?|reserve)\b(?=\s*(?:$|[.,;!?»”]|и\s|and\s))", value, re.I
    ):
        raise ValueError("Уточните вид резерва, источник, требуемую величину и действие при дефиците.")


def management_text(value):
    """Отделить обращение к заказчику от цитат и содержания работ."""
    if not isinstance(value, str):
        return
    plain = re.sub(r'«[^»]*»|“[^”]*”|"[^"]*"|https?://\S+', "", value)
    if re.search(r"[?？؟]", plain):
        raise ValueError("Поместите вопрос заказчику в questions. Способ работы определяет команда.")
    if re.search(
        r"\b(?:спросить|узнать|уточнить|выяснить)\s+у\s+(?:заказчика|клиента)\s*,?\s*как\b|"
        r"\b(?:поручить|предложить|попросить)\s+(?:заказчик|клиент)[уа]\s+"
        r"(?:разработать|спроектировать|придумать|обеспечить|выбрать\s+метод)\b|"
        r"\bask\s+(?:the\s+)?(?:customer|client)\s+(?:how\b|to\s+(?:design|implement|develop)\b)", plain, re.IGNORECASE
    ):
        raise ValueError("Команда сама определяет способ работы. Уточните недостающий факт или ресурс.")


def question(row):
    fields = {"kind", "proposal", "check", "stop", "question"}
    if not isinstance(row, dict) or row.keys() != fields:
        raise ValueError("Для вопроса нужны kind, proposal, check, stop и question.")
    if row["kind"] not in ("goal", "fact", "resource", "constraint", "decision"):
        raise ValueError("Уточните цель, факт, ресурс, ограничение или решение в полномочиях заказчика.")
    for key in ("proposal", "check", "stop", "question"):
        value = text(row[key], key)
        directive(value)
        if value.casefold() in {"-", "?", "tbd", "уточнить", "позже"}:
            raise ValueError("Опишите действие команды — " + key)
        if CLAIM.search(value.replace("ё", "е")):
            raise ValueError("Приведите решение заказчика с источником в facts.")
        if key != "question":
            management_text(value)
    request = row["question"].strip()
    if len({row[key].strip().casefold() for key in ("proposal", "check", "stop", "question")}) != 4:
        raise ValueError("Разделите предложение, проверку, условие остановки и вопрос.")
    if len(re.findall(r"[?？؟]", request)) > 1 or re.search(
        r"\b(?:как(?:им\s+(?:способом|образом))?\s+(?:(?:нам|можно|лучше|нужно|следует)\s+)*"
        r"(?:обеспечить|защитить(?:ся)?|предотвратить|исключить|проверить|реализовать|разработать|"
        r"организовать|решить|устроить|сделать|спроектировать)|"
        r"как\s+это\s+устроено|предложите\s+(?:метод|способ|процедуру)|"
        r"(?:разработайте|спроектируйте|придумайте)\s+(?:нам\s+)?(?:метод|способ|процедуру|механизм)|"
        r"како[йю]\s+(?:метод|способ|процедуру|методику)\s+(?:нам\s+)?выбрать|"
        r"how\s+(?:(?:can|should|do|would)\s+(?:we|you)\s+|to\s+)"
        r"(?:ensure|prevent|design|implement|solve|verify|protect))\b", request, re.IGNORECASE
    ):
        raise ValueError("Задайте один вопрос. Команда сама предлагает способ и проверяет его.")
    equations(row)
    return "\n\n".join(row[key].strip() for key in ("proposal", "check", "stop", "question"))


def instructions(rows):
    if not isinstance(rows, list):
        raise ValueError("Для assignments нужен список поручений.")
    keys = {"owner", "action", "object", "source", "due", "acceptance", "stop"}
    for row in rows:
        if not isinstance(row, dict) or set(row) != keys:
            raise ValueError("Укажите owner, action, object, source, due, acceptance и stop.")
        for key in keys:
            if text(row[key], key).casefold() in {"?", "-", "tbd", "уточнить", "позже"}:
                raise ValueError("Уточните поручение — " + key)
            management_text(row[key])
        if row["owner"].strip().casefold() in {"заказчик", "клиент", "customer", "client"}:
            raise ValueError("Назначьте исполнителя команды. Решение заказчика запросите через questions.")
        action = row["action"] + " " + row["object"]
        directive(action)
        management_text(action)


CLAIM = re.compile(
    r"\b(?:заказчик\s+(?:уже\s+)?(?:утвердил|согласовал|одобрил|разрешил|принял)\w*"
    r"|(?:утвержден\w*|согласован\w*|одобрен\w*)\s+(?:с\s+)?заказчиком"
    r"|заказчиком\s+(?:утвержден|согласован|одобрен)\w*"
    r"|(?:customer|client)\s+(?:has\s+)?approved|approved\s+by\s+the\s+(?:customer|client))\b", re.I
)


def fact_status(item):
    if isinstance(item, str):
        text(item, "основание")
        return "unknown"
    if not isinstance(item, dict):
        raise ValueError("Проверьте формат наблюдения.")
    if set(item) == {"object", "version", "source", "quote"}:
        return "decision"
    if set(item) != {"status", "source", "quote"} or item["status"] not in (
            "confirmed", "absent", "unknown", "conflict"):
        raise ValueError("Для наблюдения нужны status, source и quote.")
    quote = text(item["quote"], "quote")
    text(item["source"], "source")
    if item["status"] == "confirmed" and re.search(
        r"\b(?:нет|отсутству\w*|не\s+(?:собирали|предусмотрен\w*|провод\w*|подтвержден\w*|измерял\w*)|"
        r"no|not|missing|unknown|unavailable)\b", quote.replace("ё", "е"), re.IGNORECASE
    ):
        raise ValueError("В подтверждении есть отрицание. Уточните статус или приведите однозначную цитату.")
    return item["status"]


def facts(task, tracks):
    """Статус согласования берём из дословного решения об объекте и версии."""
    files = {}
    if not isinstance(tracks, dict):
        raise ValueError("Проверьте направления работы.")
    for row in tracks.values():
        if not isinstance(row, dict) or not isinstance(row.get("facts"), dict):
            raise ValueError("Проверьте сведения по направлению.")
        directive(row.get("reason"))
        management_text(row.get("reason"))
        for key, item in row["facts"].items():
            if isinstance(item, str):
                directive(item)
                management_text(item)
                if CLAIM.search(item.replace("ё", "е")):
                    raise ValueError("Для согласования нужны объект, редакция, источник и точные слова заказчика.")
                continue
            fact_status(item)
            if "status" in item:
                source, quote = item["source"], item["quote"]
                files[source] = proof(task, source)
                if quote not in teams.read_file(task, source):
                    raise ValueError("В источнике нет цитаты наблюдения — " + key)
                if CLAIM.search(quote.replace("ё", "е")):
                    raise ValueError("Для согласования нужны объект, редакция, источник и точные слова заказчика.")
                continue
            obj, version, source, quote = (text(item[k], k) for k in ("object", "version", "source", "quote"))
            files[source] = proof(task, source)
            if (quote not in teams.read_file(task, source)
                    or not re.search(r"(?<!\w)" + re.escape(obj) + r"(?!\w)", quote, re.I)
                    or not re.search(r"(?<!\w)" + re.escape(version) + r"(?!\w)", quote)):
                raise ValueError("Цитата должна содержать предмет решения и точную редакцию из источника.")
    return files
