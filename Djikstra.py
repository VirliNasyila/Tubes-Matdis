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

    except nx.NetworkXNoPath:
        print(f"Tidak ada jalur dari {stasiun_awal} ke {stasiun_tujuan}.")
    except Exception as e:
        print("Terjadi error saat mencari rute terpendek:", str(e))


if __name__ == "__main__":
    print("=== Shortest Path ===")
    cari_rute_terpendek("Bandung", "Surabaya Gubeng")
