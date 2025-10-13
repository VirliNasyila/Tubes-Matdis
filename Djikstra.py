import networkx as nx
from Stasiun import graf_stasiun

def cari_rute_terpendek(stasiun_awal, stasiun_tujuan, weight_attr='weight'):
    """
    Mencari dan mencetak jalur terpendek dari stasiun_awal ke stasiun_tujuan.
    - graf_stasiun() harus mengembalikan objek NetworkX Graph/DiGraph.
    - weight_attr: nama atribut bobot pada edge (default 'weight').
    """
    G = graf_stasiun()

    # validasi sederhana
    if G is None:
        print("Graf stasiun kosong (graf_stasiun() mengembalikan None).")
        return

    if stasiun_awal not in G:
        print(f"Node '{stasiun_awal}' tidak ditemukan di graf.")
        return

    if stasiun_tujuan not in G:
        print(f"Node '{stasiun_tujuan}' tidak ditemukan di graf.")
        return

    try:
        # Gunakan parameter yang diberikan pada fungsi
        shortest_path = nx.dijkstra_path(G, source=stasiun_awal, target=stasiun_tujuan, weight=weight_attr)
        shortest_path_length = nx.dijkstra_path_length(G, source=stasiun_awal, target=stasiun_tujuan, weight=weight_attr)

        # jumlah pemberhentian = jumlah simpul pada jalur
        jumlah_pemberhentian = len(shortest_path)

        print(f"Jalur terpendek dari {stasiun_awal} ke {stasiun_tujuan}:")
        print("  -> " + " -> ".join(shortest_path))
        print(f"Total jarak ({weight_attr}): {shortest_path_length}")
        print(f"Total pemberhentian: {jumlah_pemberhentian} stasiun\n")

    except nx.NetworkXNoPath:
        print(f"Tidak ada jalur dari {stasiun_awal} ke {stasiun_tujuan}.")
    except Exception as e:
        # Tangkap error lain agar mudah debug
        print("Terjadi error saat mencari rute terpendek:", str(e))


# Contoh penggunaan untuk tiap kereta:
if __name__ == "__main__":
    print("=== Shortest Path ===")
    cari_rute_terpendek("Bandung", "Surabaya Gubeng", weight_attr='weight')
    
