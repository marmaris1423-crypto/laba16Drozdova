from collections import Counter

def find_rare():
    user_inp= input('Введите числа через пробел ').split()
    number = [int(x) for x in user_inp]
    counts = Counter(number)
    min_freq=min(counts.values())
    for num in counts:
        if counts[num] == min_freq:
            print(f'Реже всего встречается {num}')
            return
find_rare()
#5 5 5 5  9 9 9  7 6 7  7 4 36 8 9 7 5 3  6 6 6 6