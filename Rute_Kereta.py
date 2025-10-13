import networkx as nx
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
def tampilkan_rute(G, pos, rute, warna, judul):
    plt.figure(figsize=(20, 6))

    # Gambar semua jalur dengan abu-abu terlebih dahulu 
    nx.draw(
        G, pos,
        with_labels=True,
        node_size=1000,
        node_color="lightgray",
        edge_color="lightgray",
        font_size=9,
        font_weight="bold"
    )

    # Membuat edges khusus untuk rute 
    edges_rute = [(rute[i], rute[i + 1]) for i in range(len(rute) - 1)]
    

    # Warna rute yang dilalui 
    nx.draw_networkx_nodes(G, pos, nodelist=rute, node_color=warna, node_size=1200)
    nx.draw_networkx_edges(G, pos, edgelist=edges_rute, edge_color=warna, width=3)
    nx.draw_networkx_labels(G, pos, font_size=9, font_weight="bold")

    edge_labels = nx.get_edge_attributes(G, 'weight')
    edge_labels_km = {edge: f"{w} km" for edge, w in edge_labels.items()}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels_km, font_size=8, label_pos=0.5)


    plt.title(judul, fontsize=13, fontweight="bold")
    plt.axis("off")
    plt.tight_layout()

    plt.legend(
        [judul],                 
        loc="upper right",       # posisi tulisan 
        fontsize=10,
        frameon=True,
        handlelength=0,          
        handletextpad=0,         
        markerscale=0            
)
    plt.show()


# Menampilkan rute setiap kereta
if __name__ == "__main__":
    tampilkan_rute(G, pos, rute_argo_wilis, "red", "Rute KA Argo Wilis (Bandung – Surabaya)")
    tampilkan_rute(G, pos, rute_turangga, "blue", "Rute KA Turangga (Bandung – Surabaya)")
    tampilkan_rute(G, pos, rute_mutiara_selatan, "green", "Rute KA Mutiara Selatan (Bandung – Surabaya)")
