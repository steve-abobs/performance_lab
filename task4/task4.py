import sys


def min_moves(numbers):
    numbers.sort()
    median = numbers[len(numbers) // 2]
    return sum(abs(number - median) for number in numbers)


if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8-sig') as file:
        numbers = list(map(int, file.read().split()))

    moves = min_moves(numbers)
    if moves <= 20:
        print(moves)
    else:
        print('20 ходов недостаточно для приведения всех элементов массива к одному числу')
