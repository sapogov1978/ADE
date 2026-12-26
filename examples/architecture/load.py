"""Учебные расчёты для проверки решения. Все входы синтетические."""

from collections import Counter
from fractions import Fraction
from math import ceil


def recovery(backlog, incoming, service):
    """Вернуть время разбора в секундах при постоянной скорости."""
    if min(backlog, incoming, service) < 0:
        raise ValueError("Входные значения должны быть неотрицательными.")
    if not backlog:
        return 0
    if incoming >= service:
        return None
    return Fraction(backlog, service - incoming)


def p99(values):
    """Выбрать значение по ближайшему верхнему рангу."""
    ordered = sorted(values)
    return ordered[ceil(Fraction(99 * len(ordered), 100)) - 1]


def paired(slow_second):
    """Две обязательные ветви стартуют одновременно. Время указано в миллисекундах."""
    first = [200 if index == 0 else 10 for index in range(100)]
    second = [200 if index == slow_second else 10 for index in range(100)]
    replies = [max(a, b) for a, b in zip(first, second, strict=True)]
    return p99(first), p99(second), p99(replies), sum(t > 100 for t in replies)


def partitions():
    """Сравнить маршруты одной и той же тысячи записей за секунду."""
    events = [(0 if i < 600 else i - 599, i) for i in range(1000)]
    # Остаток от деления моделирует маршрутизацию на четыре узла.
    by_tournament = Counter(tournament % 4 for tournament, player in events)
    by_player = Counter(player % 4 for tournament, player in events)
    readers = {player % 4 for tournament, player in events if tournament == 0}
    return [by_tournament[i] for i in range(4)], [by_player[i] for i in range(4)], len(readers)


if __name__ == "__main__":
    print("Остаток мощности после отказа, запросов/с", (3 - 1) * 100 - 240)
    backlog = (150 - 100) * 20
    print("Остаток очереди, задач", backlog)
    print("Разбор при продолжающемся притоке, с", recovery(backlog, 80, 100))
    print("Без запаса очередь исчезнет", "нет" if recovery(backlog, 100, 100) is None else "да")
    print("Обе задержки у одного клиента", paired(0))
    print("Задержки у разных клиентов", paired(1))
    print("Записи по турниру, по игроку, узлы чтения турнира", partitions())
