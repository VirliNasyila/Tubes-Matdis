import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from Stasiun import graf_stasiun

def visualisasi_waktu_kereta():
    G, pos = graf_stasiun()

    # Data waktu tempuh tiap KA 
    edges_argo_wilis = [
        ("Bandung", "Cipeundeuy", 108),
        ("Cipeundeuy", "Tasikmalaya", 42),
        ("Tasikmalaya", "Banjar", 43),
        ("Banjar", "Kroya", 62),
        ("Kroya", "Kutoarjo", 52),
        ("Kutoarjo", "Yogyakarta", 46),
        ("Yogyakarta", "Solo Balapan", 43),
        ("Solo Balapan", "Madiun", 67),
        ("Madiun", "Kertosono", 49),
        ("Kertosono", "Jombang", 17),
        ("Jombang", "Mojokerto", 20),
        ("Mojokerto", "Surabaya Gubeng", 34)
    ]

    edges_turangga = [
        ("Bandung", "Cipeundeuy", 107),
        ("Cipeundeuy", "Tasikmalaya", 43),
        ("Tasikmalaya", "Ciamis", 22),
        ("Ciamis", "Banjar", 24),
        ("Banjar", "Kroya", 63),
        ("Kroya", "Kebumen", 34),
        ("Kebumen", "Kutoarjo", 26),
        ("Kutoarjo", "Yogyakarta", 48),
        ("Yogyakarta", "Solo Balapan", 44),
        ("Solo Balapan", "Madiun", 68),
        ("Madiun", "Nganjuk", 34),
        ("Nganjuk", "Kertosono", 19),
        ("Kertosono", "Jombang", 15),
        ("Jombang", "Mojokerto", 20),
        ("Mojokerto", "Surabaya Gubeng", 33)
    ]

    edges_mutiara_selatan = [
        ("Bandung", "Kiaracondong", 11),
        ("Kiaracondong", "Cipeundeuy", 104),
        ("Cipeundeuy", "Tasikmalaya", 45),
        ("Tasikmalaya", "Ciamis", 23),
        ("Ciamis", "Banjar", 27),
        ("Banjar", "Sidareja", 26),
        ("Sidareja", "Maos", 34),
        ("Maos", "Kroya", 15),
        ("Kroya", "Gombong", 24),
        ("Gombong", "Kebumen", 18),
        ("Kebumen", "Kutoarjo", 23),
        ("Kutoarjo", "Yogyakarta", 50),
        ("Yogyakarta", "Solo Balapan", 44),
        ("Solo Balapan", "Madiun", 70),
        ("Madiun", "Nganjuk", 36),
        ("Nganjuk", "Kertosono", 20),
        ("Kertosono", "Jombang", 16),
        ("Jombang", "Mojokerto", 23),
        ("Mojokerto", "Surabaya Gubeng", 33)
    ]

    # Hitung total waktu tempuh tiap KA
    total_waktu = {
        "Argo Wilis": sum(w for _, _, w in edges_argo_wilis),
        "Turangga": sum(w for _, _, w in edges_turangga),
        "Mutiara Selatan": sum(w for _, _, w in edges_mutiara_selatan)
    }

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
        edge_labels = {(a, b): f"{w} mnt" for a, b, w in edges}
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
