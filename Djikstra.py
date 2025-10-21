import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
from Stasiun import graf_stasiun

def dijkstra_shortest_path(G, pos, start, end, ax=None):

    """Menampilkan hasil algoritma Dijkstra pada GUI"""
    if ax is None:
        return

    try:
        path = nx.dijkstra_path(G, start, end, weight="weight")
        edges = list(zip(path, path[1:]))

        # Gambar semua node
        nx.draw(G, pos, with_labels=True, node_color="lightblue",
                node_size=1200, edge_color="gray", ax=ax)

        # Sorot jalur terpendek
        nx.draw_networkx_edges(G, pos, edgelist=edges,
                               edge_color="red", width=4, ax=ax)
        nx.draw_networkx_nodes(G, pos, nodelist=path,
                               node_color="orange", node_size=1300, ax=ax)

        total_weight = sum(G[u][v]["weight"] for u, v in edges)
        ax.text(0.05, 0.95, f"Jalur Terpendek: {' → '.join(path)}\nTotal Jarak: {total_weight} km",
                transform=ax.transAxes, fontsize=9, color="black",
                bbox=dict(facecolor="white", alpha=0.8, edgecolor="gray"))
    except nx.NetworkXNoPath:
        ax.text(0.1, 0.9, f"Tidak ada jalur antara {start} dan {end}.",
                transform=ax.transAxes, fontsize=10, color="red")

    