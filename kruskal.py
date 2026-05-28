# algorithms/kruskal.py
import networkx as nx

def compute_mst(graph):
    mst = nx.minimum_spanning_tree(graph, weight='weight')
    return mst