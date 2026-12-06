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