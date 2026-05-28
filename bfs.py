# algorithms/bfs.py
from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque([start])

    order = []

    while queue:
        node = queue.popleft()

        if node not in visited:
            visited.add(node)
            order.append(node)

            for n in graph.neighbors(node):
                queue.append(n)

    return order