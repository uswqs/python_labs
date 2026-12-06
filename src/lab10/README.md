# ЛР10 — Структуры данных: Stack, Queue, Linked List и бенчмарки
## Задание А: стек и очередь (src/lab10/structures.py)
### **Cтек**
    Стек работает по принципу Last In First Out (последний пришел - первый ушел). 

Функции:
### `stack_push`
Добавление элемента на вершину стека

Сложность О(1): добавление в конец списка обычно занимает одно действие, а редкое расширение списка окупается множеством быстрых добавлений. 

~~~ python
def stack_push(st: list, item) -> None:
    """Добавление элемента на вершину стека"""
    st.append(item)
~~~

### `stack_pop`
Снятие верхнего элемента стека и его возвращение 

Сложность О(1): удаляет последний элемент без сдвигов, проверка пустоты тоже O(1). 

~~~ python
def stack_pop(st: list):
    """Снятие верхнего элемент стека и возвращение его.
    Если стек пуст - IndexError с объяснением ошибки"""
    if not st:
        raise IndexError("Стек пуст")
    return st.pop()
~~~

### `stack_peek`
Возвращение верхнего элемента без удаления

Сложность О(1): берёт последний элемент списка, ничего не сдвигая, проверка пустоты тоже O(1). 

~~~ python
def stack_peek(st: list):
    """Возвращение верхнего элемента без удаления.
    Если стек пуст -  None"""
    if not st:
        return None
    return st[-1]
~~~

### `stack_is_empty`
Проверка стека на пустоту

Сложность О(1): за одно действие узнаёт, есть ли в списке элементы. 

~~~ python
def stack_is_empty(st: list) -> bool:
    """Проверка стека на пустоту
    Если стек пуст - True, иначе False."""
    return not st
~~~

### `stack_is_balanced`
Проверка правильная ли скобочная последовательность для скобок (), [], {}

Сложность О(n): один проход по строке, каждая скобка кладётся/снимается со стека за O(1). 

~~~ python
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
~~~
___
### **Очередь**
    Очередь (deque) работает по принципу First In First Out (первый пришел - первый ушел).

Функции:

### `queue_enqueue`
Добавление элемента в конец очереди

Сложность О(1): дописывает элемент в конец очереди за одно действие. 

~~~ python
def queue_enqueue(q: deque, item) -> None:
    """Добавление элемента в конец очереди."""
    q.append(item)
~~~

### `queue_dequeue`
Взятие и возвращение элемента из начала очереди

Сложность О(1): забирает первый элемент очереди за одно действие. 

~~~ python
def queue_dequeue(q: deque):
    """Взятие и возвращение элемента из начала очереди.
    Если очередь пустая - IndexError с объяснением ошибки"""
    if not q:
        raise IndexError("Очередь пуста")
    return q.popleft()
~~~

### `queue_peek`
Возвращение первого элемента без удаления

Сложность О(1): смотрит на первый элемент очереди, не трогая его. 

~~~ python
def queue_peek(q: deque):
    """Возвращение первого элемента без удаления.
    Если очередь пустая - None"""
    if not q:
        return None
    return q[0]
~~~

### `queue_is_empty`
Проверка очереди на пустоту

Сложность О(1): за одно действие узнаёт, есть ли в очереди элементы. 

~~~ python
def queue_is_empty(q: deque) -> bool:
    """Проверка очереди на пустоту
    Если очередь пуста - True, иначе False."""
    return not q
~~~
___
### Примеры выполнения функций 
![](https://github.com/uswqs/python_labs/blob/main/images/lab10/structures.jpg?raw=true)
___
## Задание B: односвязный список (src/lab10/linked_list.py)
### **Linked list**
    Связный список - это цепочка узлов (Node), где каждый хранит значение (value) и ссылку на следующий (next).

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next
```

Функции:
### `ll_prepend`
Добавление элемента в начало

Сложность О(1): создаёт новый узел и сразу делает его головой — одно действие. 

~~~ python
def ll_prepend(head: Node | None, value) -> Node:
    """Добавление элемента в начало, возвращает голову"""
    return Node(value, head)
~~~

### `ll_append`
Добавление элемента в конец.

Сложность О(n): нужно пройти весь список до последнего узла, чтобы прицепить новый. 

~~~ python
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
~~~

### `ll_from_list`
Сборка списка из обычного list

Сложность О(n): проходит по всем значениям по одному разу и каждое добавляет в начало. 

~~~ python
def ll_from_list(values: list) -> Node | None:
    """Сборка списка из обычного list. 
    Если список пуст - None"""
    head = None
    for value in reversed(values):
        head = ll_prepend(head, value)
    return head
~~~

### `ll_to_list`
Собирает значения узлов в обычный список

Сложность О(n): проходит по всем идёт и складывает значения в список. 

~~~ python
def ll_to_list(head: Node | None) -> list:
    """Собирает значения узлов в обычный список"""
    values = []
    current = head
    while current is not None: 
        values.append(current.value)
        current = current.next
    return values
~~~

### `ll_length`
Счетчик количества узлов проходом от головы

Сложность О(n): проходит по всем, прибавляя к счетчику единицу. 

~~~ python
def ll_length(head: Node | None) -> int:
    """Счетчик количества узлов проходом от головы."""
    count = 0
    current = head
    while current is not None:
        count += 1
        current = current.next
    return count
~~~

### `ll_insert`
Вставка элемента по индексу idx

* Сложность О(n) - худший случай: если индекс idx в конце/за диапазоном, то проходит по всем узлам. 
* Сложность О(1) - лучший случай: если индекс idx==0, то вставка в начало без обхода. 

~~~ python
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
~~~

### `ll_remove`
Удаление первого вхождения значения value

* Сложность О(n) - худший случай: если значение в конце/его нет, то проходит по всем узлам. 
* Сложность О(1) - лучший случай: значение в голове, то сразу удаляет без обхода. 

~~~ python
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
~~~

### `ll_reverse`
Разворот списка на месте

Сложность О(n): один проход по всем узлам, разворот стрелок за O(1) на узе. 

~~~ python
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
~~~

### `ll_repr`
Возвращает строковое представление

Сложность О(n): один раз обходит список и склеивает все значения в строку. 

~~~ python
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
~~~
___
### Примеры выполнения функций 
![](https://github.com/uswqs/python_labs/blob/main/images/lab10/linked_list.jpg?raw=true)
___
## Задание C: бенчмарки (src/lab10/bench.py)
``` python
import timeit
from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend
from collections import deque

def bench_queue(n: int) -> tuple[float, float]:
    """Измерение очереди: n раз list.pop(0) против n раз deque.popleft()"""
    lst = list(range(n))
    dq = deque(range(n))
    t_list = timeit.timeit(lambda: lst.pop(0), number=n)
    t_dq = timeit.timeit(lambda: dq.popleft(), number=n)
    return t_list, t_dq

def bench_ll(n: int) -> tuple[float, float]:
    """Измерение вставки в начало: n раз list.insert(0, x) против n раз head = ll_prepend(head, x)"""
    t_list = timeit.timeit(
        'values.insert(0, 1)',
        setup='values = []',
        number=n,
    )

    t_ll = timeit.timeit(
        'head = ll_prepend(head, 1)',
        setup='head = None',
        number=n,
        globals={'ll_prepend': ll_prepend},
    )

    return t_list, t_ll

def main():
    rows = []
    for n in (10_000, 100_000):
        for name_func, func in (('queue', bench_queue), ('prepend', bench_ll)):
            t_list, t_func = func(n)
            rows.append((name_func, n, f'{t_list:.6f}', f'{t_func:.6f}', f'{(t_list / t_func):.2f}x'))
    
    print(f'{"операция":<8} | {"n":<7} | {"list":<8} | {"deque/ll":<8} | {"во сколько раз":<14}')
    print('-' * 64)
    for func, n, t_list, t_func, speedup in rows:
        print(f'{func:<8} | {n:<7} | {t_list:<8} | {t_func:<8} | {speedup:<14}')
    write_csv(rows, "data/lab10/bench.csv", ("операция", "n", "list", "deque/ll", "во сколько раз"))
    print('\nСохранено:', "data/lab10/bench.csv")

if __name__ == '__main__':
    main()
```

### Результат в терминале 
![](https://github.com/uswqs/python_labs/blob/main/images/lab10/bench_term.jpg?raw=true)

### Результат в CSV 
![](https://github.com/uswqs/python_labs/blob/main/images/lab10/bench_csv.jpg?raw=true)
___
## Выводы
* `list.pop` медленнее `deque.popleft`, и разрыв вырос в ~24 раза, потому что pop(0) сдвигает все элементы (O(n²)), а popleft - O(1).

* `list.insert` медленнее `ll_prepend`, разрыв вырос в ~17 раз, потому что insert(0, x) сдвигает элементы (O(n²)), а ll_prepend меняет одну ссылку (O(1)).