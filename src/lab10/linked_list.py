class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def ll_prepend(head: Node | None, value) -> Node:
    """Добавление элемента в начало, возвращает голову"""
    return Node(value, head)

def ll_append(head: Node | None, value) -> Node:
    """Добавление элемента в конец.
    Возвращает голову (для пустого списка — новую)."""
    new_node = Node(value)
    if head is None: #список пуст, значит новый узе и есть голова
        return new_node
    current = head
    while current.next is not None: #ищем последний узел (у которого нет следующего)
        current = current.next
    current.next = new_node #привязываем новый узел, как следующий от последнего существующего
    return head

def ll_from_list(values: list) -> Node | None:
    """Сборка списка из обычного list. 
    Если список пуст - None"""
    head = None
    for value in reversed(values):
        head = ll_prepend(head, value)
    return head

def ll_to_list(head: Node | None) -> list:
    """Собирает значения узлов в обычный список"""
    values = []
    current = head
    while current is not None: 
        values.append(current.value)
        current = current.next
    return values

def ll_length(head: Node | None) -> int:
    """Счетчик количества узлов проходом от головы."""
    count = 0
    current = head
    while current is not None:
        count += 1
        current = current.next
    return count

def ll_insert(head: Node | None, idx: int, value) -> Node:
    """Вставка элемента по индексу idx."""
    if idx < 0:
        raise IndexError("Индекс вне диапазона, должен быть >= 0")
    if idx == 0:
        return ll_prepend(head, value)
    
    count = 0
    current = head
    while count < idx - 1:
        count += 1
        current = current.next

    if current is None: 
        raise IndexError("Индекс вне диапазона")
    
    new_current =  Node(value, current.next)
    current.next = new_current
    return head

def ll_remove(head: Node | None, value) -> Node | None:
    """Удаление первого вхождения значения value.
    Если значения нет - ValueError"""
    if head is None:
        raise ValueError("Значение не найдено")
    if head.value == value:
        return head.next
    
    current = head
    while current.next is not None and current.next.value != value:
        current = current.next
    if current.next is None:
        raise ValueError("Значение не найдено")
    current.next = current.next.next   
    return head

def ll_reverse(head: Node | None) -> Node | None:
    """Разворот списка на месте"""
    if head is None:
        raise ValueError("Спиоск пуст")
    prev = None
    cur = head
    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev

def ll_repr(head: Node | None) -> str:
    """Возвращает строковое представление, например:
    [1] -> [2] -> [3] -> None; для пустого списка — None."""
    parts = []
    current = head
    while current is not None:
        parts.append(f"[{current.value}]")
        current = current.next
    parts.append("None")
    return " -> ".join(parts)

def main():
    head = ll_from_list([1, 2, 3])
    print('Исходный:', ll_repr(head))
    print('Как list:', ll_to_list(head))
    print('Длина:', ll_length(head))
    head = ll_prepend(head, 0)
    head = ll_append(head, 4)
    head = ll_insert(head, 2, 44)
    print('После вставок:', ll_repr(head))
    head = ll_remove(head, 1)
    print('После удаления:', ll_repr(head))
    print('До разворота:', ll_repr(head))
    head = ll_reverse(head)
    print('После разворота:', ll_repr(head))

if __name__=="__main__":
    main()