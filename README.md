# Dynamic Programming Algorithms

Этот проект реализует классические алгоритмы динамического программирования.

## Функциональность

### 1. Задача о рюкзаке (0-1 Knapsack)
- **knapsack(weights, values, capacity)** - находит максимальную стоимость предметов, которые можно поместить в рюкзак

### 2. Наибольшая общая подпоследовательность (LCS)
- **longest_common_subsequence(str1, str2)** - находит длину LCS двух строк
- **longest_common_subsequence_string(str1, str2)** - находит саму LCS

### 3. Разбиение числа
- **count_partitions(n)** - количество способов разбить число n на сумму положительных целых чисел

### 4. Алгоритм Флойда-Уоршелла
- **floyd_warshall(graph)** - находит кратчайшие пути между всеми парами вершин

## Использование

```python
# Задача о рюкзаке
weights = [2, 3, 4, 5]
values = [3, 4, 5, 6]
capacity = 5
print(knapsack(weights, values, capacity))

# Наибольшая общая подпоследовательность
str1 = "ABCDGH"
str2 = "AEDFHR"
print(longest_common_subsequence(str1, str2))

# Разбиение числа
n = 5
print(count_partitions(n))

# Алгоритм Флойда-Уоршелла
graph = [
    [0, 3, float('inf'), 5],
    [2, 0, float('inf'), 4],
    [float('inf'), 1, 0, float('inf')],
    [float('inf'), float('inf'), 2, 0]
]
print(floyd_warshall(graph))