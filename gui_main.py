from PySide6.QtWidgets import (
    QMainWindow, QPushButton, QLabel, QVBoxLayout,
    QWidget, QHBoxLayout, QMenu, QWidgetAction
)
from PySide6.QtGui import QPixmap, QAction
from PySide6.QtCore import Qt
from graph_canvas import GraphCanvas
from Djikstra import dijkstra_shortest_path
from Rute_Kereta import tampilkan_rute
from Waktu_Kereta import visualisasi_waktu_kereta
from Stasiun import graf_stasiun

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Analisis Efisiensi Waktu Tempuh Kereta")
        self.resize(1200, 700)
        self.setStyleSheet("background-color: #EF7D00;")

        # ==== Header ====
        title = QLabel("Analisis Efisiensi Rute Bandung–Surabaya\nKA Argo Wilis, Turangga, dan Mutiara Selatan")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: white; font-size: 22px; font-weight: bold;")
        title.setWordWrap(True)

        # ==== Logo ====
        logo = QLabel()
        pixmap = QPixmap("assets/logo_kai.png")
        logo.setPixmap(pixmap.scaled(250, 120, Qt.KeepAspectRatio))
        logo.setAlignment(Qt.AlignCenter)

        # ==== Canvas untuk grafik ====
        self.canvas = GraphCanvas()
        self.canvas.setStyleSheet("background-color: white; border-radius: 12px;")
        self.canvas.ax.set_xlim(-2, 30)
        self.canvas.ax.set_ylim(-2, 2)

        # ==== Tombol bagian atas ====
        top_layout = QHBoxLayout()
        self.btn_argo = self.create_button("RUTE KA ARGO WILIS", lambda: self.show_route("Argo Wilis"))
        self.btn_turangga = self.create_button("RUTE KA TURANGGA", lambda: self.show_route("Turangga"))
        self.btn_mutiara = self.create_button("RUTE KA MUTIARA SELATAN", lambda: self.show_route("Mutiara Selatan"))
        for b in [self.btn_argo, self.btn_turangga, self.btn_mutiara]:
            top_layout.addWidget(b)

        # ==== Tombol bagian bawah ====
        bottom_layout = QHBoxLayout()
        self.btn_graph = self.create_button("GRAPH", self.show_graph)
        self.btn_dijkstra = self.create_button("SHORTEST PATH (DIJKSTRA)", self.shortest_path)
        self.btn_analysis = self.create_button("WAKTU TEMPUH", self.analysis)
        for b in [self.btn_graph, self.btn_dijkstra, self.btn_analysis]:
            bottom_layout.addWidget(b)

        # ==== Label hasil ====
        self.label_result = QLabel("Hasil analisis akan muncul di sini...")
        self.label_result.setAlignment(Qt.AlignCenter)
        self.label_result.setStyleSheet("background-color: #003D91; color: white; padding: 8px; border-radius: 10px; font-weight: bold;")

        # ==== Layout utama ====
        layout = QVBoxLayout()
        layout.addWidget(title)
        layout.addWidget(logo)
        layout.addLayout(top_layout)
        layout.addWidget(self.canvas)
        layout.addLayout(bottom_layout)
        layout.addWidget(self.label_result)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def create_button(self, text, action):
        btn = QPushButton(text)
        btn.setStyleSheet("""
            QPushButton {
                background-color: #003D91;
                color: white;
                font-size: 18px;
                font-weight: bold;
                border-radius: 30px;
                padding: 16px 32px;
            }
            QPushButton:hover {
                background-color: #0052CC;
            }
        """)
        btn.clicked.connect(action)
        return btn

    def show_route(self, nama_kereta):
        G, pos = graf_stasiun()
        self.canvas.ax.clear()
        tampilkan_rute(G, pos, nama_kereta, self.canvas.ax)
        self.canvas.ax.set_title(f"Rute KA {nama_kereta}", fontsize=14, fontweight="bold")
        self.canvas.draw()
        self.label_result.setText(f"Menampilkan rute KA {nama_kereta}")

    def show_graph(self):
        G, pos = graf_stasiun()
        self.canvas.ax.clear()
        import networkx as nx
        nx.draw(
            G, pos,
            with_labels=True,
            node_color="lightblue",
            node_size=450,
            edge_color="gray",
            font_size=7,
            ax=self.canvas.ax
        )
        # # --- Menampilkan label jarak (dalam km) ---
        edge_labels = nx.get_edge_attributes(G, 'weight')
        edge_labels_km = {edge: f"{w} km" for edge, w in edge_labels.items()}
        # geser posisi label sedikit ke atas biar tidak menumpuk dengan garis
        offset = 0.04
        pos_labels = {k: (v[0], v[1] + offset) for k, v in pos.items()}

        nx.draw_networkx_edge_labels(
            G, pos_labels,
            edge_labels=edge_labels_km,
            font_size=6,
            font_color="black",
            rotate=False,
            bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.8),
            ax=self.canvas.ax
        )
        self.canvas.ax.set_title("Graf Rute Bandung–Surabaya", fontsize=14, fontweight="bold")
        self.canvas.draw()
        self.label_result.setText("Graf jaringan stasiun ditampilkan.")

    def shortest_path(self):
        G, pos = graf_stasiun()
        self.canvas.ax.clear()
        dijkstra_shortest_path(G, pos, "Bandung", "Surabaya Gubeng", self.canvas.ax)
        self.canvas.ax.set_title("Jalur Terpendek (Dijkstra): Bandung–Surabaya", fontsize=14, fontweight="bold")
        self.canvas.draw()
        self.label_result.setText("Rute tercepat (Dijkstra) telah ditampilkan.")

    def analysis(self):
        """Tombol WAKTU TEMPUH sekarang menampilkan atau menyembunyikan menu dropdown."""
        self.toggle_waktu_menu()

    def show_waktu_kereta_popup(self, pilihan):
        """Tampilkan visualisasi waktu untuk pilihan kereta (dipanggil dari menu popup)."""
        from Stasiun import graf_stasiun
        from Waktu_Kereta import visualisasi_waktu_kereta

        G, pos = graf_stasiun()
        self.canvas.ax.clear()
        visualisasi_waktu_kereta(G, pos, ax=self.canvas.ax, pilihan=pilihan)
        self.canvas.draw()

        self.label_result.setText(f"Visualisasi waktu tempuh KA {pilihan} ditampilkan.")

    def toggle_waktu_menu(self):
        """Tampilkan atau sembunyikan dropdown waktu tempuh di bawah tombol."""
        if hasattr(self, "menu_waktu") and self.menu_waktu.isVisible():
            self.menu_waktu.hide()
            return

        # Buat menu baru setiap kali tombol diklik (biar selalu update)
        self.menu_waktu = QMenu(self)

        # Styling menu (bentuk & warna seperti contoh)
        self.menu_waktu.setStyleSheet("""
            QMenu {
                background-color: #92ABD6;  /* biru muda seperti contoh */
                border-radius: 15px;
                padding: 10px;
            }
            QMenu::item {
                background-color: transparent;
                color: black;
                font-size: 14px;
                font-weight: bold;
                padding: 8px 20px;
                border-bottom: 2px solid black;
            }
            QMenu::item:selected {
                background-color: #5C7FB3;  /* warna biru lebih tua saat hover */
                color: white;
                border-radius: 8px;
            }
        """)

        # Tambahkan opsi menu
        for nama in ["Argo Wilis", "Turangga", "Mutiara Selatan"]:
            action = QAction(nama, self)
            action.triggered.connect(lambda checked, n=nama: self.show_waktu_kereta_popup(n))
            self.menu_waktu.addAction(action)

        for nama in ["Argo Wilis", "Turangga", "Mutiara Selatan"]:
            action = QAction(nama, self)
            action.triggered.connect(lambda checked=False, n=nama: self.show_waktu_kereta_popup(n))
            self.menu_waktu.addAction(action)

        # Atur ukuran dan posisi menu supaya terlihat keluar dari tombol
        btn_pos = self.btn_analysis.mapToGlobal(self.btn_analysis.rect().bottomLeft())
        self.menu_waktu.setFixedWidth(self.btn_analysis.width())
        self.menu_waktu.popup(btn_pos)

    def show_waktu_kereta_popup(self, pilihan):
        """Tampilkan visualisasi waktu untuk kereta yang dipilih dari menu."""
        G, pos = graf_stasiun()
        self.canvas.ax.clear()

        if pilihan == "Tampilkan Semua":
            for nama in ["Argo Wilis", "Turangga", "Mutiara Selatan"]:
                visualisasi_waktu_kereta(G, pos, ax=self.canvas.ax, pilihan=nama)
        else:
            visualisasi_waktu_kereta(G, pos, ax=self.canvas.ax, pilihan=pilihan)

        self.canvas.draw()
        self.label_result.setText(f"Visualisasi waktu tempuh KA {pilihan} ditampilkan.")

        # Tutup menu setelah klik
        if hasattr(self, "menu_waktu"):
            self.menu_waktu.hide()

