import customtkinter as ctk

from ui.graphs import RealtimeGraph
from monitor import SystemMonitor
from sensors import SensorManager


class DashboardFrame(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(parent)

        self.monitor = SystemMonitor()
        self.sensors = SensorManager()

        self.build()

        self.after(
            1000,
            self.update_dashboard
        )

    def build(self):

        self.cpu_label = ctk.CTkLabel(
            self,
            text="CPU: 0%"
        )

        self.cpu_label.pack(
            pady=10,
            padx=10,
            anchor="w"
        )

        self.freq_label = ctk.CTkLabel(
            self,
            text="Clock: 0 MHz"
        )

        self.freq_label.pack(
            pady=10,
            padx=10,
            anchor="w"
        )

        self.mem_label = ctk.CTkLabel(
            self,
            text="RAM: 0%"
        )

        self.mem_label.pack(
            pady=10,
            padx=10,
            anchor="w"
        )

        self.temp_label = ctk.CTkLabel(
            self,
            text="Temperatura: --"
        )

        self.temp_label.pack(
            pady=10,
            padx=10,
            anchor="w"
        )

        self.cores_frame = ctk.CTkFrame(
            self
        )

        self.cores_frame.pack(
            fill="x",
            padx=10,
            pady=10
        )

        self.core_labels = []

    def update_dashboard(self):

        total_cpu = (
            self.monitor.get_total_cpu()
        )

        self.cpu_label.configure(
            text=f"CPU: {total_cpu:.1f}%"
        )

        freq = (
            self.monitor.get_frequency()
        )

        self.freq_label.configure(
            text=f"Clock: {freq:.0f} MHz"
        )

        memory = (
            self.monitor.get_memory()
        )

        self.mem_label.configure(
            text=f"RAM: {memory['percent']}%"
        )

        temps = (
            self.sensors.get_temperatures()
        )

        if temps:

            avg_temp = (
                sum(
                    t["temp"]
                    for t in temps
                )
                / len(temps)
            )

            self.temp_label.configure(
                text=f"Temperatura: {avg_temp:.1f}°C"
            )

        usage = (
            self.monitor.get_cpu_usage()
        )

        while (
            len(self.core_labels)
            < len(usage)
        ):

            label = ctk.CTkLabel(
                self.cores_frame,
                text=""
            )

            label.pack(
                anchor="w"
            )

            self.core_labels.append(
                label
            )

        for index, value in enumerate(usage):

            self.core_labels[
                index
            ].configure(
                text=f"CPU {index}: {value:.1f}%"
            )

        self.after(
            1000,
            self.update_dashboard
        )