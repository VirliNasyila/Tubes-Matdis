from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

class GraphCanvas(FigureCanvas):
    def __init__(self):
        self.fig = Figure(figsize=(8, 5))
        self.ax = self.fig.add_subplot(111)
        super().__init__(self.fig)
