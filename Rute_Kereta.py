import networkx as nx
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from Stasiun import graf_stasiun

G, pos = graf_stasiun()

# Rute Setiap Kereta (berdasarkan urutan stasiun)
rute_argo_wilis = [
    "Bandung", "Cipeundeuy", "Tasikmalaya", "Banjar",
    "Kroya", "Kutoarjo", "Yogyakarta", "Solo Balapan",
    "Madiun", "Kertosono", "Jombang", "Mojokerto", "Surabaya Gubeng"
]

rute_turangga = [
    "Bandung", "Cipeundeuy", "Tasikmalaya", "Ciamis", "Banjar",
    "Kroya", "Kebumen", "Kutoarjo", "Yogyakarta", "Solo Balapan",
    "Madiun", "Nganjuk", "Kertosono", "Jombang", "Mojokerto", "Surabaya Gubeng"
]

rute_mutiara_selatan = [
    "Bandung", "Kiaracondong", "Cipeundeuy", "Tasikmalaya", "Ciamis",
    "Banjar", "Sidareja", "Maos", "Kroya", "Gombong",
    "Kebumen", "Kutoarjo", "Yogyakarta", "Solo Balapan",
    "Madiun", "Nganjuk", "Kertosono", "Jombang",
    "Mojokerto", "Surabaya Gubeng"
]

# Menampilkan Rute
def tampilkan_rute(G, pos, nama_kereta, ax=None):
    """Menampilkan rute kereta tertentu ke dalam area grafik GUI"""
    if ax is None:
        return

    if nama_kereta == "Argo Wilis":
        edges = list(zip(rute_argo_wilis, rute_argo_wilis[1:]))
        color = "red"
    elif nama_kereta == "Turangga":
        edges = list(zip(rute_turangga, rute_turangga[1:]))
        color = "blue"
    elif nama_kereta == "Mutiara Selatan":
        edges = list(zip(rute_mutiara_selatan, rute_mutiara_selatan[1:]))
        color = "green"
    else:
        return

    nx.draw(G, pos, with_labels=True, node_color="lightblue",
            node_size=1200, edge_color="gray", font_size=9, ax=ax)
    nx.draw_networkx_edges(G, pos, edgelist=edges,
                           edge_color=color, width=3, ax=ax)
    ax.legend([nama_kereta], loc="upper left")