import networkx as nx
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from Stasiun import graf_stasiun

def visualisasi_waktu_kereta(G, pos, ax=None):
    """Menampilkan perbandingan rute dan waktu tempuh tiga KA"""
    if ax is None:
        return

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
        ("Mojokerto", "Surabaya Gubeng", 31)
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
    total_argo = sum(w for _, _, w in edges_argo_wilis)
    total_turangga = sum(w for _, _, w in edges_turangga)
    total_mutiara = sum(w for _, _, w in edges_mutiara_selatan)

    # Gambar graf semua rute
    nx.draw(G, pos, with_labels=True, node_color="lightgray",
            node_size=450, edge_color="gray", font_size=7, ax=ax)

    nx.draw_networkx_edges(G, pos, edgelist=[(a, b) for a, b, _ in edges_argo_wilis],
                           edge_color="red", width=2, ax=ax, label=f"Argo Wilis ({total_argo} mnt)")
    nx.draw_networkx_edges(G, pos, edgelist=[(a, b) for a, b, _ in edges_turangga],
                           edge_color="blue", width=2, ax=ax, label=f"Turangga ({total_turangga} mnt)")
    nx.draw_networkx_edges(G, pos, edgelist=[(a, b) for a, b, _ in edges_mutiara_selatan],
                           edge_color="green", width=2, ax=ax, label=f"Mutiara Selatan ({total_mutiara} mnt)")
    edge_labels = {}
    for (a, b, w) in edges_argo_wilis + edges_turangga + edges_mutiara_selatan:
        edge_labels[(a, b)] = f"{w} mnt"

    # Sedikit geser posisi label agar tidak menimpa garis
    offset = 0.04
    pos_labels = {k: (v[0], v[1] + offset) for k, v in pos.items()}

    nx.draw_networkx_edge_labels(
        G, pos_labels,
        edge_labels=edge_labels,
        font_size=7,
        font_color="black",
        rotate=False,
        bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.8),
        ax=ax
    )

    ax.legend(loc="upper left", bbox_to_anchor=(-0.13, 1), fontsize=9)
