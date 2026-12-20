import sys
from fractions import Fraction


def point_position(x, y, cx, cy, a, b):
    # Считаем в рациональных числах для точного сравнения на границе.
    s = ((x - cx) / a) ** 2 + ((y - cy) / b) ** 2
    if s == 1:
        return 0
    return 1 if s < 1 else 2


def main(ellipse_path, points_path):
    with open(ellipse_path, encoding='utf-8-sig') as file:
        cx, cy, a, b = map(Fraction, file.read().split())

    with open(points_path, encoding='utf-8-sig') as file:
        for line in file:
            if line.strip():
                x, y = map(Fraction, line.split())
                print(point_position(x, y, cx, cy, a, b))


if __name__ == '__main__':
    main(*sys.argv[1:])
