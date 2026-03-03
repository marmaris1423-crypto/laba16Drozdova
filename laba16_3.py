from collections import deque
def merge_queues():
# 1. Ввод данных и создание очередей
    # Вводим числа через пробел
    list1 = map(int, input("Введите первую возрастающую последовательность: ").split())
    list2 = map(int, input("Введите вторую возрастающую последовательность: ").split())
    queue1 = deque(list1)
    queue2 = deque(list2)
    result = deque()
    while queue1 and queue2:
        if queue1[0] <= queue2[0]:
            result.append(queue1.popleft())
        else:
            result.append(queue2.popleft())
    while queue1:
        result.append(queue1.popleft())
    while queue2:
        result.append(queue2.popleft())

    print('Обьединенная очередь',list(result))
merge_queues()
#1 5 8 12 34 56
#1 3 6 7 12 14 21 58