import networkx as nx
import matplotlib.pyplot as plt

def graf_stasiun():
    G = nx.Graph()

    # --- Menambahkan edges (dengan jarak dalam km) ---
    edges = [
        ("Bandung", "Kiaracondong", 5),
        ("Bandung", "Cipeundeuy", 58),
        ("Kiaracondong", "Cipeundeuy", 54),
        ("Cipeundeuy", "Tasikmalaya", 29),
        ("Tasikmalaya", "Ciamis", 15),
        ("Tasikmalaya", "Banjar", 36),
        ("Ciamis", "Banjar", 21),
        ("Banjar", "Sidareja", 32),
        ("Banjar", "Kroya", 83),
        ("Sidareja", "Maos", 39),
        ("Maos", "Kroya", 13),
        ("Kroya", "Gombong", 28),
        ("Kroya", "Kebumen", 45),
        ("Kroya", "Kutoarjo", 73),
        ("Gombong", "Kebumen", 19),
        ("Kebumen", "Kutoarjo", 27),
        ("Kutoarjo", "Yogyakarta", 51),
        ("Yogyakarta", "Solo Balapan", 57),
        ("Solo Balapan", "Madiun", 78),
        ("Madiun", "Nganjuk", 42),
        ("Madiun", "Kertosono", 64),
        ("Nganjuk", "Kertosono", 22),
        ("Kertosono", "Jombang", 15),
        ("Jombang", "Mojokerto", 24),
        ("Mojokerto", "Surabaya Gubeng", 42)
    ]
    for a, b, w in edges:
        G.add_edge(a, b, weight=w)

    # --- Posisi agar rapi ---
    pos = {
        "Bandung": (-1, 0),
        "Kiaracondong": (1.5, 0.8),
        "Cipeundeuy": (3, 0),
        "Tasikmalaya": (3.5, -0.6),
        "Ciamis": (6, 0.4),
        "Banjar": (7.5, -0.6),
        "Sidareja": (9, 0.3),
        "Maos": (10.5, 0.8),
        "Kroya": (12, 0),
        "Gombong": (13.5, -0.6),
        "Kebumen": (15, 0.4),
        "Kutoarjo": (16.5, 0),
        "Yogyakarta": (18, 0.8),
        "Solo Balapan": (19.5, 0),
        "Madiun": (21, -0.6),
        "Nganjuk": (22.5, 0.4),
        "Kertosono": (24, 0),
        "Jombang": (25.5, -0.6),
        "Mojokerto": (27, 0.4),
        "Surabaya Gubeng": (28.5, 0)
    }

    # --- Visualisasi graf ---
    plt.figure(figsize=(20, 6))
    nx.draw(
        G, pos,
        with_labels=True,
        node_size=1200,
        node_color="skyblue",
        font_size=9,
        font_weight="bold",
        edge_color="gray",
        width=1.5
    )

    # --- Menampilkan label jarak (dalam km) ---
    edge_labels = nx.get_edge_attributes(G, 'weight')
    edge_labels_km = {edge: f"{w} km" for edge, w in edge_labels.items()}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels_km, font_size=8, label_pos=0.5)

    plt.title("Graf Jaringan Stasiun Kereta Api (Bandung – Surabaya) dengan Jarak (km)",
              fontsize=14, fontweight="bold")
    plt.axis("off")
    plt.tight_layout()
    plt.show()

    return G, pos


if __name__ == "__main__":
    graf_stasiun()
