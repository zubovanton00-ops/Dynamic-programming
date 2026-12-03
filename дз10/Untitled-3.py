def count_partitions(n):
    """
    Возвращает количество способов разбить число n на сумму натуральных чисел.

    Порядок слагаемых не важен: 4 = 3+1 и 4 = 1+3 считаются одним способом.
    """
    dp = [0] * (n + 1)
    dp[0] = 1  

    for part in range(1, n + 1):        
        for k in range(part, n + 1):    
            dp[k] += dp[k - part]

    return dp[n]

for n in range(1, 8):
    print(f"n = {n}: {count_partitions(n)} способов")

print()
print("Разбиения числа 4:")
for a in range(1, 5):
    for b in range(a, 5):
        for c in range(b, 5):
            for d in range(c, 5):
                if a + b + c + d == 4:
                    print("  4 =", " + ".join(map(str, [x for x in (a, b, c, d) if x])))