"""Вариант 4: два способа измерить расстояние между прямоугольниками."""

from math import hypot


def cg_distance(x1, y1, x2, y2, x3, y3, x4, y4) -> float:
    """Вернуть евклидово расстояние между центрами с точностью до 0,01."""
    dx = (x1 + x2) - (x3 + x4)
    dy = (y1 + y2) - (y3 + y4)
    return round(hypot(dx, dy) / 2, 2)


def corner_distance(x1, y1, x2, y2, x3, y3, x4, y4) -> float:
    """Вернуть сумму расстояний между соответствующими углами."""
    top_left = hypot(x1 - x3, y1 - y3)
    bottom_right = hypot(x2 - x4, y2 - y4)
    return round(top_left + bottom_right, 2)


if __name__ == "__main__":
    coordinates = (1, 2, 3, 0, 3, 4, 5, 2)
    print(f"Координаты: {coordinates}")
    print(f"Расстояние между центрами: {cg_distance(*coordinates):.2f}")
    print(f"Сумма расстояний между углами: {corner_distance(*coordinates):.2f}")
