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