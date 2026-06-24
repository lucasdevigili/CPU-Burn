import customtkinter as ctk

from multiprocessing import freeze_support
from ui.dashboard import DashboardFrame
from ui.settings import SettingsFrame

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class CPUBurnApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("CPU Burn - Lucas G. Devigili e Arthur H. Damann")
        self.geometry("1400x800")

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.settings = SettingsFrame(self)
        self.settings.grid(row=0, column=0, sticky="ns")

        self.dashboard = DashboardFrame(self)
        self.dashboard.grid(row=0, column=1, sticky="nsew")


if __name__ == "__main__":

    freeze_support()

    app = CPUBurnApp()
    app.mainloop()