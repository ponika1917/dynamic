## 3. dynamic_programming.py


def knapsack(weights, values, capacity):
    """
    Решает задачу о рюкзаке с помощью динамического программирования.

    Args:
        weights: список весов предметов
        values: список стоимостей предметов
        capacity: вместимость рюкзака

    Returns:
        Максимальная стоимость предметов, которые можно поместить в рюкзак
    """
    n = len(weights)
    # Создаем таблицу DP размером (n+1) x (capacity+1)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    # Заполняем таблицу DP
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i - 1] <= w:
                # Выбираем максимум между включением и исключением предмета
                dp[i][w] = max(dp[i - 1][w], values[i - 1] + dp[i - 1][w - weights[i - 1]])
            else:
                # Предмет не помещается, берем значение без него
                dp[i][w] = dp[i - 1][w]

    return dp[n][capacity]


def longest_common_subsequence(str1, str2):
    """
    Находит длину наибольшей общей подпоследовательности двух строк.

    Args:
        str1: первая строка
        str2: вторая строка

    Returns:
        Длина LCS
    """
    m, n = len(str1), len(str2)
    # Создаем таблицу DP размером (m+1) x (n+1)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Заполняем таблицу DP
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if str1[i - 1] == str2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[m][n]


def longest_common_subsequence_string(str1, str2):
    """
    Находит саму наибольшую общую подпоследовательность двух строк.

    Args:
        str1: первая строка
        str2: вторая строка

    Returns:
        LCS строка
    """
    m, n = len(str1), len(str2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Заполняем таблицу DP
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if str1[i - 1] == str2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # Восстанавливаем LCS
    lcs = []
    i, j = m, n
    while i > 0 and j > 0:
        if str1[i - 1] == str2[j - 1]:
            lcs.append(str1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    return ''.join(reversed(lcs))


def count_partitions(n):
    """
    Находит количество способов разбить число n на сумму положительных целых чисел.

    Args:
        n: число для разбиения

    Returns:
        Количество разбиений
    """
    # dp[i] будет хранить количество разбиений числа i
    dp = [0] * (n + 1)
    dp[0] = 1  # Базовый случай: разбиение 0 - пустое множество

    # Для каждого числа от 1 до n
    for i in range(1, n + 1):
        # Для каждого j от i до n
        for j in range(i, n + 1):
            dp[j] += dp[j - i]

    return dp[n]


def floyd_warshall(graph):
    """
    Алгоритм Флойда-Уоршелла для нахождения кратчайших путей между всеми парами вершин.

    Args:
        graph: матрица смежности графа, где graph[i][j] - вес ребра из i в j,
               float('inf') означает отсутствие ребра

    Returns:
        Матрица кратчайших расстояний между всеми парами вершин
    """
    n = len(graph)
    # Создаем копию графа для работы
    dist = [row[:] for row in graph]

    # Алгоритм Флойда-Уоршелла
    for k in range(n):
        for i in range(n):
            for j in range(n):
                # Если путь через вершину k короче
                if dist[i][j] > dist[i][k] + dist[k][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist


def print_matrix(matrix):
    """Красиво печатает матрицу"""
    for row in matrix:
        print([int(x) if x != float('inf') else '∞' for x in row])


def demonstrate_knapsack():
    """Демонстрация задачи о рюкзаке"""
    print("=== Задача о рюкзаке ===")

    weights = [2, 3, 4, 5]
    values = [3, 4, 5, 6]
    capacity = 5

    print(f"Веса: {weights}")
    print(f"Стоимости: {values}")
    print(f"Вместимость рюкзака: {capacity}")

    max_value = knapsack(weights, values, capacity)
    print(f"Максимальная стоимость: {max_value}")


def demonstrate_lcs():
    """Демонстрация наибольшей общей подпоследовательности"""
    print("\n=== Наибольшая общая подпоследовательность ===")

    str1 = "ABCDGH"
    str2 = "AEDFHR"

    print(f"Строка 1: {str1}")
    print(f"Строка 2: {str2}")

    lcs_length = longest_common_subsequence(str1, str2)
    lcs_string = longest_common_subsequence_string(str1, str2)

    print(f"Длина LCS: {lcs_length}")
    print(f"LCS: {lcs_string}")


def demonstrate_partitions():
    """Демонстрация разбиения числа"""
    print("\n=== Разбиение числа ===")

    numbers = [4, 5, 6]

    for n in numbers:
        count = count_partitions(n)
        print(f"Количество разбиений числа {n}: {count}")


def demonstrate_floyd_warshall():
    """Демонстрация алгоритма Флойда-Уоршелла"""
    print("\n=== Алгоритм Флойда-Уоршелла ===")

    # Пример графа с 4 вершинами
    graph = [
        [0, 3, float('inf'), 5],
        [2, 0, float('inf'), 4],
        [float('inf'), 1, 0, float('inf')],
        [float('inf'), float('inf'), 2, 0]
    ]

    print("Исходная матрица смежности:")
    print_matrix(graph)

    shortest_paths = floyd_warshall(graph)

    print("\nМатрица кратчайших путей:")
    print_matrix(shortest_paths)


def run_tests():
    """Запуск тестов всех алгоритмов"""
    print("=== Тестирование алгоритмов ===")

    # Тест задачи о рюкзаке
    weights = [1, 2, 3]
    values = [6, 10, 12]
    capacity = 5
    assert knapsack(weights, values, capacity) == 22
    print("✓ Задача о рюкзаке: пройдено")

    # Тест LCS
    str1 = "AGGTAB"
    str2 = "GXTXAYB"
    assert longest_common_subsequence(str1, str2) == 4
    assert longest_common_subsequence_string(str1, str2) == "GTAB"
    print("✓ LCS: пройдено")

    # Тест разбиения числа
    assert count_partitions(4) == 5  # Разбиения: 4, 3+1, 2+2, 2+1+1, 1+1+1+1
    print("✓ Разбиение числа: пройдено")

    # Тест Флойда-Уоршелла
    graph = [
        [0, 5, float('inf'), 10],
        [float('inf'), 0, 3, float('inf')],
        [float('inf'), float('inf'), 0, 1],
        [float('inf'), float('inf'), float('inf'), 0]
    ]
    result = floyd_warshall(graph)
    assert result[0][3] == 9  # Путь 0->1->2->3: 5+3+1=9
    print("✓ Флойд-Уоршелл: пройдено")


if __name__ == "__main__":
    # Запуск демонстраций
    demonstrate_knapsack()
    demonstrate_lcs()
    demonstrate_partitions()
    demonstrate_floyd_warshall()

    print("\n" + "=" * 50)
    run_tests()

    print("\n=== Все алгоритмы успешно протестированы ===")