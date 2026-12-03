INF = float("inf")


def floyd_warshall(matrix):
    """
    Алгоритм Флойда-Уоршелла.

    Параметры:
        matrix — квадратная матрица весов рёбер; отсутствие ребра — INF,
                 диагональ — 0

    Возвращает:
        новая матрица dist, где dist[i][j] — длина кратчайшего пути из i в j
    """
    n = len(matrix)

    dist = [row[:] for row in matrix]

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist


graph = [
    [0,   3,   INF, 7],
    [8,   0,   2,   INF],
    [5,   INF, 0,   1],
    [2,   INF, INF, 0],
]
dist = floyd_warshall(graph)
for row in dist:
    print([("INF" if x == INF else x) for x in row])