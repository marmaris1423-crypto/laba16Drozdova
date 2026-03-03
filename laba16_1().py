class Node:
    def __init__(self,data):
        self.data = data #значение в ячейке узла
        self.next = None #указатель

class LinkedList:
    def __init__(self):
        self.head = None
    #Добавление элемента в конец
    def append(self,data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    #Удаление элемента из начала
    def pop_front(self):
        if not self.head:
            return None

        removed_data = self.head.data
        self.head = self.head.next
        return removed_data

    #Удалление с конца
    def pop_back(self):
        if not self.head:
            return None
        if not self.head.next:
            removed_data = self.head.data
            self.head = None
            return removed_data
        #Ищем предпоследний узел
        current = self.head
        while current.next.next:
            current = current.next
        removed_data = current.next.data
        current.next = None
        return removed_data

    #Поиск первого вхождения элемента
    def find(self,value):
        current = self.head
        index = 0
        while current:
            if current.data == value:
                return index
            current = current.next
            index +=1
        return -1

    def display(self):
        nodes = []
        current = self.head
        while current:
            nodes.append(f"[{current.data}]")
            current = current.next
        print(" -> ".join(nodes) + " -> None")

ll = LinkedList()
print("Добавляем элементы 10, 20, 30:")
ll.append(10)
ll.append(20)
ll.append(30)
ll.display()
