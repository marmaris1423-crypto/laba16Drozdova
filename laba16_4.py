from collections import deque
def reorder():
    list1=map(int,input('ведите последовательность ').split())
    d = deque(list1)
    res = deque()
    while d:
        num = d.popleft()
        if num <0:
            res.appendleft(num)
        else:
            res.append(num)
    return res
final = reorder()
print(list(final))
#-12 34 67 83 6 57 6 -23 -47