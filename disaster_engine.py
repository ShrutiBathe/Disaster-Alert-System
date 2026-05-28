# core/disaster_engine.py
import random

def mark_disaster_zones(graph, num=5):
    nodes = list(graph.nodes)
    disaster = random.sample(nodes, num)

    severity = {n: random.randint(1,5) for n in disaster}

    return disaster, severity


def select_priority_zones(disaster, severity):
    # Greedy → highest severity first
    return sorted(disaster, key=lambda x: severity[x], reverse=True)