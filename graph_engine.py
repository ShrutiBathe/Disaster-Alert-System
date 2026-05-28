# core/graph_engine.py
import networkx as nx
import random

def load_graph():
    G = nx.grid_2d_graph(7,7)
    G = nx.convert_node_labels_to_integers(G)

    for u,v in G.edges():
        G[u][v]['weight'] = random.randint(1,10)

    return G