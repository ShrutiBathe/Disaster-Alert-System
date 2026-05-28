# algorithms/dijkstra.py
import heapq

def dijkstra(graph, start, end):
    pq = [(0,start,[])]
    visited = set()

    while pq:
        cost,node,path = heapq.heappop(pq)

        if node in visited:
            continue

        path = path + [node]
        visited.add(node)

        if node == end:
            return path,cost

        for n in graph.neighbors(node):
            w = graph[node][n]['weight']
            heapq.heappush(pq,(cost+w,n,path))

    return [],float('inf')