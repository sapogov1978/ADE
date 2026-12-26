"""Учебные проверки Handmade. Для запуска достаточно Python 3.11."""

from dataclasses import dataclass, replace
from fractions import Fraction
from statistics import median


def split_fields(row):
    return row.split(",")


def export_fields(row):
    return split_fields(row)


def preview_fields(row):
    fields = split_fields(row)
    return fields[:-1] if fields[-1] == "" else fields


@dataclass(frozen=True)
class State:
    angle: int
    touched: bool = False


def input_step(state, kind, value, *, broken=False):
    """Для поворота на 180° выбираем положительное направление. Шаг ограничен 3°."""
    if kind == "release":
        return replace(state, touched=False)
    if kind != "touch" or not 0 <= value < 360:
        raise ValueError("Неизвестная команда или неверный угол.")
    delta = value - state.angle
    if not broken:
        delta %= 360
        if delta > 180:
            delta -= 360
    turn = max(-3, min(3, delta))
    return State((state.angle + turn) % 360, True)


def replay(snapshot, events, *, broken=False):
    state, previous, trace = snapshot, None, []
    for tick, order, kind, value in events:
        if previous is not None and (tick, order) <= previous:
            raise ValueError("Нарушен порядок событий.")
        previous = tick, order
        state = input_step(state, kind, value, broken=broken)
        trace.append((previous, state))
    return trace


def first_difference(left, right):
    if len(left) != len(right):
        raise ValueError("Разное число событий.")
    for (key, a), (other, b) in zip(left, right):
        if key != other:
            raise ValueError("Разные входные команды по времени.")
        if a != b:
            return key, a, b
    return None


def direction_probe(angle, target):
    """Независимый эталон. Сравнить длины двух дуг без вызова обработчика."""
    forward = (target - angle) % 360
    backward = (angle - target) % 360
    movement = min(forward, 3) if forward <= backward else -min(backward, 3)
    return (angle + movement) % 360


def intervals(a, b):
    """Только осевые прямоугольники ненулевой площади. Координаты x0, y0, x1, y1."""
    for box in (a, b):
        if not (box[0] < box[2] and box[1] < box[3]):
            raise ValueError("Нужен прямоугольник ненулевой площади.")
    return [(a[k], a[k + 2], b[k], b[k + 2]) for k in (0, 1)]


def minkowski(a, b):
    # Каждая пара содержит пределы проекции разности A − B.
    axes = [(amin - bmax, amax - bmin) for amin, amax, bmin, bmax in intervals(a, b)]
    if any(lo > 0 or hi < 0 for lo, hi in axes):
        return "зазор"
    return "касание" if any(0 in axis for axis in axes) else "перекрытие"


def intersection(a, b):
    overlap = min(min(hi, top) - max(lo, bottom) for lo, hi, bottom, top in intervals(a, b))
    return "зазор" if overlap < 0 else "касание" if overlap == 0 else "перекрытие"


def timing(samples):
    if not samples or any(duration <= 0 or count <= 0 for duration, count in samples):
        raise ValueError("Нужны положительные длительности и объёмы блоков.")
    times = [Fraction(duration, count) for duration, count in samples]
    return min(times), median(times), max(times)


def main():
    print("Экспорт и просмотр", export_fields("а,"), preview_fields("а,"))
    for start, target in ((359, 1), (1, 359)):
        events = [(8, 0, "touch", target), (8, 1, "release", 0)]
        expected = replay(State(start), events)
        faulty = replay(State(start), events, broken=True)
        key, good, bad = first_difference(expected, faulty)
        if good.angle != direction_probe(start, target):
            raise RuntimeError("Расхождение с эталоном дуг.")
        print(f"Переход {start}° → {target}°. Такт {key[0]}, команда {key[1]}. Ожидали {good.angle}°, получили {bad.angle}°.")
    a = (0, 0, 2, 2)
    for x in (1, 2, 3):
        b = (x, 1, x + 1, 3)
        if minkowski(a, b) != intersection(a, b):
            raise RuntimeError("Разные ответы для прямоугольников.")
        print("Граница x =", x, minkowski(a, b))
    print("Время операции, мкс. Минимум, медиана и максимум", *timing([(90, 10), (160, 20), (70, 5)]))


if __name__ == "__main__":
    main()
