import networkx as nx
import matplotlib

if __name__ == "__main__":
    matplotlib.use("TkAgg")
else:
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
            node_size=450, edge_color="gray", font_size=7, ax=ax)
    nx.draw_networkx_edges(G, pos, edgelist=edges,
                           edge_color=color, width=2, ax=ax)

    edge_labels = nx.get_edge_attributes(G, "weight")
    edge_labels_km = {edge: f"{w} km" for edge, w in edge_labels.items()}

    # Geser label sedikit agar tidak menumpuk di garis
    offset = 0.04  # nilai bisa disesuaikan
    pos_label = {k: (v[0], v[1] + offset) for k, v in pos.items()}

    nx.draw_networkx_edge_labels(
        G, pos_label, edge_labels=edge_labels_km,
        font_size=6,
        font_color="black",
        rotate=False,
        bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.8),
        ax=ax
    )
    
    ax.legend([nama_kereta], loc="upper left", bbox_to_anchor=(-0.13, 1), fontsize=9)

if __name__ == "__main__":
    import matplotlib.pyplot as plt

    print("Pilih nama kereta yang ingin ditampilkan:")
    print("1. Argo Wilis\n2. Turangga\n3. Mutiara Selatan")
    pilihan = input("Masukkan pilihan (1/2/3): ")

    if pilihan == "1":
        nama_kereta = "Argo Wilis"
    elif pilihan == "2":
        nama_kereta = "Turangga"
    elif pilihan == "3":
        nama_kereta = "Mutiara Selatan"
    else:
        print("Pilihan tidak valid.")
        exit()

    G, pos = graf_stasiun()
    fig, ax = plt.subplots(figsize=(10, 4))
    tampilkan_rute(G, pos, nama_kereta, ax=ax)
    ax.set_title(f"Rute KA {nama_kereta} (Mode CLI)")
    plt.tight_layout()
    plt.show()