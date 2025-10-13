import networkx as nx
from Rute_Kereta import graf_stasiun

def cari_rute_terpendek(stasiun_awal, stasiun_tujuan):
    G = graf_stasiun()

    try:
        jalur = nx.shortest_path(G, source=stasiun_awal, target=stasiun_tujuan)
        jarak = len(jalur) - 1  # jumlah edge antar stasiun
        print(f"Rute tercepat dari {stasiun_awal} ke {stasiun_tujuan}:")
        print(" → ".join(jalur))
        print(f"Total pemberhentian: {jarak} stasiun\n")
    except nx.NetworkXNoPath:
        print(f"Tidak ada jalur dari {stasiun_awal} ke {stasiun_tujuan}")

# Contoh penggunaan untuk tiap kereta:
if __name__ == "__main__":
    print("=== Rute Kereta Argo Wilis ===")
    cari_rute_terpendek("Bandung", "Surabaya Gubeng")

    print("=== Rute Kereta Turangga ===")
    cari_rute_terpendek("Bandung", "Surabaya Gubeng")

    print("=== Rute Kereta Pasundan ===")
    cari_rute_terpendek("Kiaracondong", "Surabaya Gubeng")
