from PySide6.QtWidgets import QMainWindow, QVBoxLayout, QWidget
from graph_canvas import GraphCanvas

class GraphWindow(QMainWindow):
    def __init__(self, title="Hasil Visualisasi"):
        super().__init__()
        self.setWindowTitle(title)
        self.resize(1000, 700)

        # widget utama dan layout
        central_widget = QWidget()
        layout = QVBoxLayout(central_widget)

        # canvas grafik
        self.canvas = GraphCanvas()
        layout.addWidget(self.canvas)

        self.setCentralWidget(central_widget)
