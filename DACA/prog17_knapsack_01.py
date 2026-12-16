def knapsack(weights, profits, capacity, n):
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(profits[i - 1] + dp[i - 1][w - weights[i - 1]], dp[i - 1][w])
            else:
                dp[i][w] = dp[i - 1][w]

    selected = []
    res, w = dp[n][capacity], capacity
    for i in range(n, 0, -1):
        if res != dp[i - 1][w]:
            selected.append(i - 1)
            res -= profits[i - 1]
            w -= weights[i - 1]

    return dp[n][capacity], selected[::-1]

profits = [60, 100, 120]
weights = [10, 20, 30]
capacity = 50
n = len(profits)

max_profit, items = knapsack(weights, profits, capacity, n)
print(f"Item Weights: {weights}")
print(f"Item Profits: {profits}")
print(f"Knapsack Capacity: {capacity}")
print(f"Maximum Profit = {max_profit}")
print(f"Selected Item Indices = {items}")
