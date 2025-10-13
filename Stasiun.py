import networkx as nx
import matplotlib.pyplot as plt

def graf_stasiun():
    G = nx.Graph()

    # --- Menambahkan edges (sesuai adjacency list terbaru dan benar) ---
    edges = [
        ("Bandung", "Kiaracondong"),
        ("Bandung", "Cipeundeuy"),
        ("Kiaracondong", "Cipeundeuy"),
        ("Cipeundeuy", "Tasikmalaya"),
        ("Tasikmalaya", "Ciamis"),
        ("Tasikmalaya", "Banjar"),
        ("Ciamis", "Banjar"),
        ("Banjar", "Sidareja"),
        ("Banjar", "Kroya"),
        ("Sidareja", "Maos"),
        ("Maos", "Kroya"),
        ("Kroya", "Gombong"),
        ("Kroya", "Kebumen"),
        ("Kroya", "Kutoarjo"),
        ("Gombong", "Kebumen"),
        ("Kebumen", "Kutoarjo"),
        ("Kutoarjo", "Yogyakarta"),
        ("Yogyakarta", "Solo Balapan"),
        ("Solo Balapan", "Madiun"),
        ("Madiun", "Nganjuk"),
        ("Madiun", "Kertosono"),
        ("Nganjuk", "Kertosono"),
        ("Kertosono", "Jombang"),
        ("Jombang", "Mojokerto"),
        ("Mojokerto", "Surabaya Gubeng")
    ]
    G.add_edges_from(edges)

    # --- Posisi stasiun agar membentuk jalur rapi (Bandung di kiri, Surabaya di kanan) ---
    pos = {
        "Bandung": (0, 0),
        "Kiaracondong": (1.5, 0.8),
        "Cipeundeuy": (3, 0),
        "Tasikmalaya": (4.5, -0.6),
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
    plt.title("Graf Jaringan Stasiun Kereta Api (Bandung – Surabaya)", fontsize=14, fontweight="bold")
    plt.axis("off")
    plt.tight_layout()
    plt.show()

    return G,pos


if __name__ == "__main__":
    graf_stasiun()
