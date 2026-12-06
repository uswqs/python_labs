from collections import deque

def stack_push(st: list, item) -> None:
    """Добавление элемента на вершину стека"""
    st.append(item)

def stack_pop(st: list):
    """Снятие верхнего элемент стека и возвращение его.
    Если стек пуст - IndexError с объяснением ошибки"""
    if not st:
        raise IndexError("Стек пуст")
    return st.pop()

def stack_peek(st: list):
    """Возвращение верхнего элемента без удаления.
    Если стек пуст -  None"""
    if not st:
        return None
    return st[-1]

def stack_is_empty(st: list) -> bool:
    """Проверка стека на пустоту
    Если стек пуст - True, иначе False."""
    return not st


def queue_enqueue(q: deque, item) -> None:
    """Добавление элемента в конец очереди."""
    q.append(item)

def queue_dequeue(q: deque):
    """Взятие и возвращение элемента из начала очереди.
    Если очередь пустая - IndexError с объяснением ошибки"""
    if not q:
        raise IndexError("Очередь пуста")
    return q.popleft()

def queue_peek(q: deque):
    """Возвращение первого элемента без удаления.
    Если очередь пустая - None"""
    if not q:
        return None
    return q[0]

def queue_is_empty(q: deque) -> bool:
    """Проверка очереди на пустоту
    Если очередь пуста - True, иначе False."""
    return not q

def stack_is_balanced(s: str) -> bool:
    """Проверка правильная ли скобочная последовательность для скобок (), [], {}"""
    st = []
    pairs = {")": "(", "}": "{", "]": "["}
    for i in s:
        if i in "([{":
            stack_push(st, i)
        elif i in pairs:
            if stack_is_empty(st) or stack_peek(st) != pairs[i]:
                return False
            stack_pop(st)
    return True


def main():
    st = []
    print(f"Стек: {st}, стек пуст? - {stack_is_empty(st)}")
    stack_push(st, 1)
    stack_push(st, 2)
    stack_push(st, 3)
    print(f"Стек после stack_push: {st}")
    print(f"Последний элемент стека: {stack_peek(st)}")
    stack_pop(st)
    print(f"Cтек после stack_pop: {st}")

    q = deque()
    print(f"Очередь пуста? - {queue_is_empty(q)}")
    queue_enqueue(q, 1)
    queue_enqueue(q, 2)
    queue_enqueue(q, 3)
    print(f"Очередь после queue_enqueue: ", list(q))
    print(f"Последний элемент очереди: {queue_peek(q)}")
    queue_dequeue(q)
    print(f"Очередь после queue_dequeue: ", list(q))

if __name__=="__main__":
    main()