import matplotlib.pyplot as plt
import networkx as nx
from Stasiun import graf_stasiun

def cari_rute_terpendek(stasiun_awal, stasiun_tujuan, weight_attr='weight'):
    G, _ = graf_stasiun()  # Ambil hanya grafnya

    if stasiun_awal not in G or stasiun_tujuan not in G:
        print(f"Node tidak ditemukan dalam graf.")
        return

    try:
        shortest_path = nx.dijkstra_path(G, stasiun_awal, stasiun_tujuan, weight=weight_attr)
        shortest_path_length = nx.dijkstra_path_length(G, stasiun_awal, stasiun_tujuan, weight=weight_attr)
        jumlah_pemberhentian = len(shortest_path)

        print(f"Jalur terpendek dari {stasiun_awal} ke {stasiun_tujuan}:")
        print("  -> " + " -> ".join(shortest_path))
        print(f"Total jarak: {shortest_path_length} km")
        print(f"Total pemberhentian: {jumlah_pemberhentian} stasiun\n")

        pos = {
        "Bandung": (-1, 0),
        "Kiaracondong": (1.5, 0.8),
        "Cipeundeuy": (3, 0),
        "Tasikmalaya": (3.5, -0.6),
        "Ciamis": (6, 0.4),
        "Banjar": (7.5, -0.6),
        "Sidareja": (9, 0.3),
        "Maos": (10.5, 0.8),
        "Kroya": (12, 0),
        "Gombong": (13.5, -0.6),
        "Kebumen": (15, 0.4),
        "Kutoarjo": (16.5, 0),
        "Yogyakarta": (18, 0.8),
        "Solo Balapan": (19.5, 0),
        "Madiun": (21, -0.6),
        "Nganjuk": (22.5, 0.4),
        "Kertosono": (24, 0),
        "Jombang": (25.5, -0.6),
        "Mojokerto": (27, 0.4),
        "Surabaya Gubeng": (28.5, 0)
        }

        edge_labels = nx.get_edge_attributes(G, 'weight')

        # Visualisasi jalur terpendek
        path_edges = list(zip(shortest_path, shortest_path[1:]))
        nx.draw(G, pos, with_labels=True, node_color='lightyellow', font_weight='bold', node_size=700)
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='red', width=2)
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
        plt.title("Jalur Terpendek dari Stasiun Bandung ke Stasiun Surabaya Gubeng")
        plt.show()

    except nx.NetworkXNoPath:
        print(f"Tidak ada jalur dari {stasiun_awal} ke {stasiun_tujuan}.")
    except Exception as e:
        print("Terjadi error saat mencari rute terpendek:", str(e))


if __name__ == "__main__":
    print("=== Shortest Path ===")
    cari_rute_terpendek("Bandung", "Surabaya Gubeng")
