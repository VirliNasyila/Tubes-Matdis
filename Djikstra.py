import networkx as nx
from Stasiun import graf_stasiun

def cari_rute_terpendek(stasiun_awal, stasiun_tujuan):
    G = graf_stasiun()

    try:
        # Mencari jalur terpendek dari 'Stasiun Bandung' ke 'Stasiun Surabaya Gubeng'
        shortest_path = nx.dijkstra_path(G, source='Bandung', target='Surabaya Gubeng')
        shortest_path_length = nx.dijkstra_path_length(G, source='Bandung', target='Surabaya Gubeng')

        print(f"Jalur terpendek dari Stasiun Bandung ke Surabaya Gubeng: {shortest_path}")
        print(f"Jarak tempuh terdekat: {shortest_path_length} km")
        # print(f"Total pemberhentian: {jarak} stasiun\n")
    except nx.NetworkXNoPath:
        print(f"Tidak ada jalur dari {stasiun_awal} ke {stasiun_tujuan}")

# Contoh penggunaan untuk tiap kereta:
if __name__ == "__main__":
    print("=== Shortest Path ===")
    cari_rute_terpendek("Bandung", "Surabaya Gubeng")
