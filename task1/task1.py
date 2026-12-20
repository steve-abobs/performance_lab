import sys


def circular_path(n, m):
    # Последний элемент интервала входит и в следующий интервал.
    step = m - 1
    index = 0
    path = []
    while True:
        path.append(str(index + 1))
        index = (index + step) % n
        if index == 0:
            return ''.join(path)


if __name__ == '__main__':
    n1, m1, n2, m2 = map(int, sys.argv[1:])
    print(circular_path(n1, m1) + circular_path(n2, m2))
