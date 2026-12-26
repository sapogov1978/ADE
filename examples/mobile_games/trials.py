"""Независимые учебные примеры для проверки решений без движка и личных данных."""

from fractions import Fraction
from itertools import permutations, product


def reachable(steps, speed, start=0):
    """Вернуть достижимые границы после каждой цели на прямой."""
    low = high = start
    if speed < 0:
        raise ValueError("Нужен неотрицательный предел перемещения.")
    for left, right in steps:
        if left > right:
            raise ValueError("Границы цели заданы в обратном порядке.")
        low, high = max(left, low - speed), min(right, high + speed)
        if low > high:
            yield None
            return
        yield low, high


def enumerate_paths(steps, speed, start=0):
    """Перебрать все короткие пути по целым клеткам независимо от расчёта границ."""
    cells = [range(a, b + 1) for a, b in steps]
    for path in product(*cells):
        if all(abs(a - b) <= speed for a, b in zip((start,) + path, path)):
            yield path


def fixed_steps(frames, step, limit):
    """Сохранить остаток и долг тактов. Все длительности указаны в целых мс."""
    if step <= 0 or limit <= 0:
        raise ValueError("Шаг и лимит должны быть положительными.")
    ticks = debt = 0
    for duration in frames:
        if duration < 0:
            raise ValueError("Отрицательный интервал.")
        debt += duration
        due = min(limit, debt // step)
        ticks += due
        debt -= due * step
    return ticks, debt


def plane_hit(distance, radius, velocity, surface, interval):
    """Одномерный эталон для плоскости, обращённой к положительным координатам."""
    if radius < 0 or interval < 0 or distance < radius:
        raise ValueError("Модель требует начальное положение вне поверхности.")
    if surface <= velocity:
        return None
    instant = Fraction(distance - radius) / (surface - velocity)
    return instant if instant <= interval else None


def reaction_window(visible, deadline, delay, travel):
    """Слагаемые времени не перекрываются. Отрицательный запас означает недостижимость."""
    if min(delay, travel) < 0:
        raise ValueError("Проверьте длительности.")
    return deadline - visible - delay - travel


def wrapped_angle(a, b):
    """Кратчайшее расстояние на окружности в градусах."""
    return abs((a - b + 180) % 360 - 180)


def next_round(events):
    """Учебная политика. Один запрос повтора после рекламы, приложение должно быть активно."""
    closed = foreground = False
    result = []
    for index, event in enumerate(events):
        if event == "closed":
            closed = True
        elif event == "foreground":
            foreground = True
        elif event == "background":
            foreground = False
        else:
            raise ValueError("Неизвестное событие.")
        if closed and foreground and not result:
            result.append(index)
    return result


if __name__ == "__main__":
    route = [(2, 4), (-3, -2)]
    print("Границы пути и полный перебор", list(reachable(route, 3)), list(enumerate_paths(route, 3)))
    print("Касание, с", plane_hit(2, Fraction(1, 2), -2, 1, Fraction(3, 5)))
    print("Время до реакции, мс", reaction_window(0, 180, 40, 150))
    print("Между точками шва, градусов", wrapped_angle(359, 1))
    print("Такты и остаток, мс", fixed_steps([7, 28], 10, 2))
    for seq in sorted(set(permutations(("closed", "closed", "foreground")))):
        print("Переход к повтору", seq, next_round(seq))
