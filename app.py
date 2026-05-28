# ui/app.py

import sys
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)
import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

from core.graph_engine import load_graph
from core.disaster_engine import mark_disaster_zones, select_priority_zones
from algorithms.dijkstra import dijkstra
from algorithms.bfs import bfs
from algorithms.kruskal import compute_mst

# ---------- UI STYLE ---------- #

st.set_page_config(layout="wide")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(to right, #141e30, #243b55);
    color: white;
}
h1 { text-align:center; color:#00ffcc; }
.card {
    background: rgba(255,255,255,0.1);
    padding: 10px;
    border-radius: 10px;
    margin: 5px;
}
</style>
""", unsafe_allow_html=True)

# ---------- TITLE ---------- #

st.title("🚨 Smart Disaster Response System")
st.markdown("""
<h3 style="text-align:center; 
           color:#FFD700; 
           font-weight:bold;
           text-shadow: 1px 1px 3px black;">
Multi-Algorithm Rescue Optimization Dashboard
</h3>
""", unsafe_allow_html=True)

# ---------- LOAD GRAPH ---------- #

graph = load_graph()
nodes = list(graph.nodes)

# ---------- SIDEBAR ---------- #

st.sidebar.header("⚙️ Controls")

rescue_team = st.sidebar.selectbox("Rescue Base", nodes)

# ---------- DISASTER ---------- #

disaster, severity = mark_disaster_zones(graph)

priority = select_priority_zones(disaster, severity)

st.markdown("""
<h2 style="
    text-align:left;
    color:#00ffcc;
    font-weight:bold;
    margin-top:20px;
">
🔥 Disaster Zones (Priority Based)
</h2>
""", unsafe_allow_html=True)


for n in priority:
    st.markdown(f"""
    <div style="
        background-color: rgba(0,0,0,0.5);
        padding: 12px;
        border-radius: 10px;
        margin-bottom: 8px;
        color: white;
        font-size: 16px;
        border: 2px solid #00ffcc;
    ">
    🚨 Zone: <span style="color:#ff4b4b; font-weight:bold;">{n}</span> <br>
    ⚠ Severity: <span style="color:#FFD700; font-weight:bold;">{severity[n]}</span>
    </div>
    """, unsafe_allow_html=True)

# ---------- BFS EXPLORATION ---------- #


st.markdown("""
<style>

/* ---------- BUTTON STYLE FIX ---------- */

.stButton > button {
    background: linear-gradient(135deg, #ff4b4b, #ff6f61);
    color: white;
    font-weight: bold;
    border-radius: 10px;
    padding: 10px 18px;
    border: none;
    box-shadow: 0 4px 10px rgba(0,0,0,0.3);
    transition: 0.3s ease;
}

/* Hover effect */
.stButton > button:hover {
    background: linear-gradient(135deg, #00ffcc, #00c9a7);
    color: black;
    transform: scale(1.05);
}

/* Active click effect */
.stButton > button:active {
    transform: scale(0.97);
}

</style>
""", unsafe_allow_html=True)
if st.button("🔍 Explore Area (BFS)"):
    order = bfs(graph, rescue_team)
    st.write("Exploration Order:", order)

# ---------- RESCUE ROUTE ---------- #

if st.button("🚑 Compute Rescue Routes"):

    st.subheader("🚑 Rescue Routing (Dijkstra)")

    routes = []

    for zone in priority[:3]:
        path, cost = dijkstra(graph, rescue_team, zone)
        routes.append((zone, path))

        st.write(f"Zone {zone} → Path: {path}")

# ---------- MST ---------- #

if st.button("🌐 Build Relief Network (MST)"):

    mst = compute_mst(graph)

    pos = nx.spring_layout(mst)

    plt.figure(figsize=(6,5))
    nx.draw(mst, pos, with_labels=True, node_color="lightgreen")

    st.pyplot(plt)

# ---------- GRAPH VISUAL ---------- #

st.markdown("""
<h2 style="
    color:#00ffcc;
    font-weight:bold;
    margin-top:25px;
">
📍 Map Visualization
</h2>
""", unsafe_allow_html=True)

pos = nx.spring_layout(graph)

plt.figure(figsize=(6,5))

nx.draw(graph, pos, with_labels=True)

nx.draw_networkx_nodes(graph, pos, nodelist=disaster, node_color='red')

st.pyplot(plt)