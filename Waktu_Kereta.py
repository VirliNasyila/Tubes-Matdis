import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from Stasiun import graf_stasiun

def visualisasi_waktu_kereta():
    G, pos = graf_stasiun()

    # Data waktu tempuh tiap KA 
    edges_argo_wilis = [
        ("Bandung", "Cipeundeuy", 58),
        ("Cipeundeuy", "Tasikmalaya", 29),
        ("Tasikmalaya", "Banjar", 36),
        ("Banjar", "Kroya", 83),
        ("Kroya", "Kutoarjo", 73),
        ("Kutoarjo", "Yogyakarta", 51),
        ("Yogyakarta", "Solo Balapan", 57),
        ("Solo Balapan", "Madiun", 78),
        ("Madiun", "Kertosono", 64),
        ("Kertosono", "Jombang", 15),
        ("Jombang", "Mojokerto", 24),
        ("Mojokerto", "Surabaya Gubeng", 42)
    ]

    edges_turangga = [
        ("Bandung", "Cipeundeuy", 58),
        ("Cipeundeuy", "Tasikmalaya", 29),
        ("Tasikmalaya", "Ciamis", 15),
        ("Ciamis", "Banjar", 21),
        ("Banjar", "Kroya", 83),
        ("Kroya", "Kebumen", 45),
        ("Kebumen", "Kutoarjo", 27),
        ("Kutoarjo", "Yogyakarta", 51),
        ("Yogyakarta", "Solo Balapan", 57),
        ("Solo Balapan", "Madiun", 78),
        ("Madiun", "Nganjuk", 42),
        ("Nganjuk", "Kertosono", 22),
        ("Kertosono", "Jombang", 15),
        ("Jombang", "Mojokerto", 24),
        ("Mojokerto", "Surabaya Gubeng", 42)
    ]

    edges_mutiara_selatan = [
        ("Bandung", "Kiaracondong", 5),
        ("Kiaracondong", "Cipeundeuy", 54),
        ("Cipeundeuy", "Tasikmalaya", 29),
        ("Tasikmalaya", "Ciamis", 15),
        ("Ciamis", "Banjar", 21),
        ("Banjar", "Sidareja", 32),
        ("Sidareja", "Maos", 39),
        ("Maos", "Kroya", 13),
        ("Kroya", "Gombong", 28),
        ("Gombong", "Kebumen", 19),
        ("Kebumen", "Kutoarjo", 27),
        ("Kutoarjo", "Yogyakarta", 51),
        ("Yogyakarta", "Solo Balapan", 57),
        ("Solo Balapan", "Madiun", 78),
        ("Madiun", "Nganjuk", 42),
        ("Nganjuk", "Kertosono", 22),
        ("Kertosono", "Jombang", 15),
        ("Jombang", "Mojokerto", 24),
        ("Mojokerto", "Surabaya Gubeng", 42)
    ]

    # Kecepatan rata-rata (km/jam)
    kecepatan = {
        "Argo Wilis": 60,
        "Turangga": 59,
        "Mutiara Selatan": 63
    }

    # Hitung total waktu tiap KA berdasarkan kecepatan 
    def hitung_total_waktu(edges, speed):
        return sum((jarak / speed) * 60 for _, _, jarak in edges)  

    total_waktu = {
        "Argo Wilis": hitung_total_waktu(edges_argo_wilis, kecepatan["Argo Wilis"]),
        "Turangga": hitung_total_waktu(edges_turangga, kecepatan["Turangga"]),
        "Mutiara Selatan": hitung_total_waktu(edges_mutiara_selatan, kecepatan["Mutiara Selatan"])
    }

    # KA tercepat 
    ka_tercepat = min(total_waktu, key=total_waktu.get)
    print("=== Total Waktu Tempuh Masing-masing KA ===")
    for ka, w in total_waktu.items():
        print(f"{ka:<17} : {w:.1f} menit")
    print(f"\nWaktu Tempuh Tercepat: {ka_tercepat} ({total_waktu[ka_tercepat]:.1f} menit)\n")

    # Fungsi bantu gambar rute 
    def gambar_rute(edges, warna, nama_ka, total):
        edges_rute = [(a, b) for a, b, _ in edges]
        fig, ax = plt.subplots(figsize=(10, 6))
        nx.draw(G, pos, with_labels=True, node_size=1000, node_color="lightgray",
                edge_color="lightgray", font_size=9, font_weight="bold", ax=ax)
        nx.draw_networkx_edges(G, pos, edgelist=edges_rute, edge_color=warna, width=3, ax=ax)
        nx.draw_networkx_nodes(G, pos,
                               nodelist=list({n for edge in edges_rute for n in edge}),
                               node_color=warna, node_size=1200, ax=ax)
        edge_labels = {(a, b): f"{w} km" for a, b, w in edges}
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8, ax=ax)
        ax.set_title(f"Waktu Tempuh KA {nama_ka} (Total: {total:.1f} menit)", fontsize=13, fontweight="bold")
        ax.axis("off")
        legend_patch = Patch(facecolor=warna, label=f"{nama_ka} ({total:.1f} mnt)")
        ax.legend(handles=[legend_patch], loc="upper right")
        plt.show()

    # Gambar semua rute 
    gambar_rute(edges_argo_wilis, "red", "Argo Wilis", total_waktu["Argo Wilis"])
    gambar_rute(edges_turangga, "blue", "Turangga", total_waktu["Turangga"])
    gambar_rute(edges_mutiara_selatan, "green", "Mutiara Selatan", total_waktu["Mutiara Selatan"])


if __name__ == "__main__":
    visualisasi_waktu_kereta()
