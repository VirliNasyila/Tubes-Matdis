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
                node_size=450, font_size=7, edge_color="gray", ax=ax)

        # Sorot jalur terpendek
        nx.draw_networkx_edges(G, pos, edgelist=edges, 
                               edge_color="red", width=2, ax=ax)
        nx.draw_networkx_nodes(G, pos, nodelist=path, 
                               node_color="orange", node_size=450, ax=ax)
        # # --- Menampilkan label jarak (dalam km) ---
        edge_labels = nx.get_edge_attributes(G, 'weight')
        edge_labels_km = {edge: f"{w} km" for edge, w in edge_labels.items()}
        # geser posisi label sedikit ke atas biar tidak menumpuk dengan garis
        offset = 0.04
        pos_labels = {k: (v[0], v[1] + offset) for k, v in pos.items()}

        nx.draw_networkx_edge_labels(
            G, pos_labels,
            edge_labels=edge_labels_km,
            font_size=6,
            font_color="black",
            rotate=False,
            bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.8),
            ax=ax
        )
        total_weight = sum(G[u][v]["weight"] for u, v in edges)
        ax.text(0.96, 0.01, f"Total Jarak: {total_weight} km",
                transform=ax.transAxes, fontsize=10, color="black",
                verticalalignment="bottom",
                bbox=dict(facecolor="white", alpha=0.8, edgecolor="gray"))
    except nx.NetworkXNoPath:
        ax.text(0.1, 0.9, f"Tidak ada jalur antara {start} dan {end}.",
                transform=ax.transAxes, fontsize=10, color="red")

    