import networkx as nx
import matplotlib.pyplot as plt

# Graph
G = nx.Graph()

# Menambahkan edges antar stasiun 
edges = [
    ("Bandung", "Cipeundeuy"),
    ("Kiaracondong", "Rancaekek"),
    ("Rancaekek", "Kiaracondong"),
    ("Rancaekek", "Cibatu"),
    ("Cibatu", "Rancaekek"),
    ("Cibatu", "Cipeundeuy"),
    ("Cipeundeuy", "Bandung"),
    ("Cipeundeuy", "Cibatu"),
    ("Cipeundeuy", "Tasikmalaya"),
    ("Tasikmalaya", "Cipeundeuy"),
    ("Tasikmalaya", "Ciamis"),
    ("Tasikmalaya", "Banjar"),
    ("Ciamis", "Tasikmalaya"),
    ("Ciamis", "Banjar"),
    ("Banjar", "Tasikmalaya"),
    ("Banjar", "Ciamis"),
    ("Banjar", "Sidareja"),
    ("Banjar", "Kroya"),
    ("Sidareja", "Banjar"),
    ("Sidareja", "Maos"),
    ("Maos", "Sidareja"),
    ("Maos", "Kroya"),
    ("Kroya", "Banjar"),
    ("Kroya", "Maos"),
    ("Kroya", "Gombong"),
    ("Kroya", "Kutoarjo"),
    ("Gombong", "Kroya"),
    ("Gombong", "Kebumen"),
    ("Kebumen", "Gombong"),
    ("Kebumen", "Kroya"),
    ("Kebumen", "Kutoarjo"),
    ("Kutoarjo", "Kebumen"),
    ("Kutoarjo", "Kroya"),
    ("Kutoarjo", "Wates"),
    ("Kutoarjo", "Yogyakarta"),
    ("Wates", "Kutoarjo"),
    ("Wates", "Lempuyangan"),
    ("Lempuyangan", "Wates"),
    ("Lempuyangan", "Klaten"),
    ("Yogyakarta", "Kutoarjo"),
    ("Yogyakarta", "Solo Balapan"),
    ("Klaten", "Lempuyangan"),
    ("Klaten", "Purwosari"),
    ("Purwosari", "Klaten"),
    ("Purwosari", "Sragen"),
    ("Solo Balapan", "Yogyakarta"),
    ("Solo Balapan", "Madiun"),
    ("Sragen", "Purwosari"),
    ("Sragen", "Walikukun"),
    ("Walikukun", "Sragen"),
    ("Walikukun", "Magetan"),
    ("Magetan", "Walikukun"),
    ("Magetan", "Madiun"),
    ("Madiun", "Solo Balapan"),
    ("Madiun", "Magetan"),
    ("Madiun", "Caruban"),
    ("Madiun", "Kertosono"),
    ("Madiun", "Nganjuk"),
    ("Caruban", "Madiun"),
    ("Caruban", "Nganjuk"),
    ("Nganjuk", "Caruban"),
    ("Nganjuk", "Madiun"),
    ("Nganjuk", "Kertosono"),
    ("Nganjuk", "Jombang"),
    ("Kertosono", "Madiun"),
    ("Kertosono", "Nganjuk"),
    ("Kertosono", "Jombang"),
    ("Jombang", "Kertosono"),
    ("Jombang", "Nganjuk"),
    ("Jombang", "Mojokerto"),
    ("Mojokerto", "Jombang"),
    ("Mojokerto", "Surabaya Gubeng"),
    ("Surabaya Gubeng", "Mojokerto"),
]

# Menambahkan edges ke graf
G.add_edges_from(edges)

# Visualisasi graf
plt.figure(figsize=(15, 8))
pos = nx.spring_layout(G, seed=42)
nx.draw(
    G, pos,
    with_labels=True,
    node_size=1000,
    node_color="lightblue",
    font_size=9,
    font_weight="bold"
)
plt.title("Graf Jaringan Stasiun Kereta Api (Bandung - Surabaya)", fontsize=14)
plt.show()
