import networkx as nx
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from Stasiun import graf_stasiun

def visualisasi_waktu_kereta(G, pos, ax=None, pilihan=None):
    """Menampilkan perbandingan rute dan waktu tempuh tiga KA"""
    if ax is None or pilihan is None:
        return

    # Data waktu tempuh tiap KA 
    data_kereta = {
        "Argo Wilis" : [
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
            ("Mojokerto", "Surabaya Gubeng", 31)
        ],
        "Turangga" : [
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
        ],
        "Mutiara Selatan" : [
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
    }

    warna = {
        "Argo Wilis": "red",
        "Turangga": "blue",
        "Mutiara Selatan": "green"
    }

    if pilihan not in data_kereta:
        return

    # Ambil data edge sesuai pilihan kereta
    edges = data_kereta[pilihan]
    total_waktu = sum(w for _, _, w in edges)

    # Bersihkan area plot
    ax.clear()

    # Gambar seluruh node & edge abu-abu
    nx.draw(G, pos, with_labels=True,
            node_color="lightgray", node_size=450,
            edge_color="lightgray", font_size=7, ax=ax)

    # Gambar rute pilihan
    nx.draw_networkx_edges(G, pos,
                           edgelist=[(a, b) for a, b, _ in edges],
                           edge_color=warna[pilihan], width=2.5, ax=ax,
                           label=f"{pilihan} ({total_waktu} mnt)")

    # Tambahkan label waktu tempuh di setiap edge
    edge_labels = {(a, b): f"{w} mnt" for a, b, w in edges}
    pos_labels = {k: (v[0], v[1] + 0.04) for k, v in pos.items()}
    nx.draw_networkx_edge_labels(G, pos_labels, edge_labels=edge_labels,
                                 font_size=6, font_color="black",
                                 bbox=dict(boxstyle="round,pad=0.1",
                                           fc="white", ec="none", alpha=0.8),
                                 ax=ax)

    # Judul dan legenda
    ax.set_title(f"Rute KA {pilihan} (Total Waktu: {total_waktu} menit)",
                 fontsize=10, fontweight="bold")
    ax.legend(loc="upper left", bbox_to_anchor=(-0.13, 1),
              fontsize=8, frameon=True)