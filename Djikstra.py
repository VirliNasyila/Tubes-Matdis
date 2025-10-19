import matplotlib.pyplot as plt
import networkx as nx
from Stasiun import graf_stasiun

def cari_rute_terpendek(stasiun_awal, stasiun_tujuan, weight_attr='weight'):
    G, pos = graf_stasiun()  # Ambil hanya grafnya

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

        edge_labels = nx.get_edge_attributes(G, 'weight')

        # Visualisasi jalur terpendek
        path_edges = list(zip(shortest_path, shortest_path[1:]))
        nx.draw(G, pos, with_labels=True, node_color='lightyellow', font_weight='bold', node_size=700)
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='red', width=2)
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
        plt.title("Jalur Terpendek dari Stasiun Bandung ke Stasiun Surabaya Gubeng")
        plt.text(1.0, 1.0, f"Shortest Path: {stasiun_awal} → {stasiun_tujuan}",
            horizontalalignment='right', verticalalignment='top',
            transform=plt.gca().transAxes, fontsize=12, fontweight='bold')
        plt.show()

    except nx.NetworkXNoPath:
        print(f"Tidak ada jalur dari {stasiun_awal} ke {stasiun_tujuan}.")
    except Exception as e:
        print("Terjadi error saat mencari rute terpendek:", str(e))


if __name__ == "__main__":
    print("=== Shortest Path ===")
    cari_rute_terpendek("Bandung", "Surabaya Gubeng")
