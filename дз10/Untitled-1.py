def knapsack(weights, values, capacity):
    """
    Задача о рюкзаке (0/1) методом динамического программирования.

    Параметры:
        weights  — список весов предметов
        values   — список стоимостей предметов
        capacity — вместимость рюкзака

    Возвращает:
        (максимальная стоимость, список индексов выбранных предметов)
    """
    n = len(weights)

    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        wi, vi = weights[i - 1], values[i - 1]
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]
            if wi <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - wi] + vi)

    selected = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(i - 1)
            w -= weights[i - 1]
    selected.reverse()

    return dp[n][capacity], selected

weights  = [2, 3, 4, 5]
values   = [3, 4, 5, 6]
capacity = 5

best, items = knapsack(weights, values, capacity)

print("Максимальная стоимость:", best)   # 7
print("Выбранные предметы:")
for i in items:
    print(f"  предмет {i}: вес {weights[i]}, стоимость {values[i]}")