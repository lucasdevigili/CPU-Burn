import customtkinter as ctk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


class RealtimeGraph(ctk.CTkFrame):

    def __init__(
        self,
        parent,
        title="CPU Usage"
    ):

        super().__init__(parent)

        self.history = []

        self.figure = Figure(
            figsize=(6, 3),
            dpi=100
        )

        self.ax = (
            self.figure.add_subplot(111)
        )

        self.ax.set_title(title)

        self.canvas = (
            FigureCanvasTkAgg(
                self.figure,
                self
            )
        )

        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )

    def add_point(
        self,
        value
    ):

        self.history.append(
            value
        )

        if len(self.history) > 60:
            self.history.pop(0)

        self.redraw()

    def redraw(self):

        self.ax.clear()

        self.ax.plot(
            self.history
        )

        self.canvas.draw_idle()