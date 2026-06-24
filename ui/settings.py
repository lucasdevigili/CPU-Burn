import os

import customtkinter as ctk

from stress import StressManager


class SettingsFrame(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(
            parent,
            width=350
        )

        self.manager = StressManager()

        self.core_vars = []

        self.build()

    def update_load_label(self, value):

        self.load_label.configure(
            text=f"Carga: {int(value)}%"
        )

    def select_all(self):

        for var in self.core_vars:
            var.set(True)

    def clear_all(self):

        for var in self.core_vars:
            var.set(False)

    def build(self):

        ctk.CTkLabel(
            self,
            text="CPU Burn",
            font=("Arial", 22, "bold")
        ).pack(
            pady=20
        )

        # ------------------------
        # Modo de stress
        # ------------------------

        self.mode = ctk.StringVar(
            value="loop"
        )

        modes = [
            ("Loop", "loop"),
            ("Fatorial", "factorial"),
            ("Raiz", "sqrt"),
            ("Primos", "prime")
        ]

        for text, value in modes:

            ctk.CTkRadioButton(
                self,
                text=text,
                variable=self.mode,
                value=value
            ).pack(
                anchor="w",
                padx=20
            )

        # ------------------------
        # Carga
        # ------------------------

        self.load_label = ctk.CTkLabel(
            self,
            text="Carga: 100%"
        )

        self.load_label.pack(
            padx=20,
            pady=(10, 0)
        )

        self.load_slider = ctk.CTkSlider(
            self,
            from_=1,
            to=100,
            command=self.update_load_label
        )

        self.load_slider.set(100)

        self.load_slider.pack(
            fill="x",
            padx=20,
            pady=(0, 20)
        )

        # ------------------------
        # Tempo total
        # ------------------------

        self.duration = ctk.CTkEntry(
            self,
            placeholder_text="Tempo (seg)"
        )

        self.duration.pack(
            fill="x",
            padx=20,
            pady=10
        )

        separator = ctk.CTkFrame(
            self,
            height=2
        )

        separator.pack(
            fill="x",
            padx=20,
            pady=15
        )

        # ------------------------
        # Intermitência
        # ------------------------

        ctk.CTkLabel(
            self,
            text="Configurações de Intermitência",
            font=("Arial", 14, "bold")
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 10)
        )

        self.run_time = ctk.CTkEntry(
            self,
            placeholder_text="Executar (seg)"
        )

        self.run_time.pack(
            fill="x",
            padx=20,
            pady=5
        )

        self.sleep_time = ctk.CTkEntry(
            self,
            placeholder_text="Pausar (seg)"
        )

        self.sleep_time.pack(
            fill="x",
            padx=20,
            pady=5
        )

        self.intermittent = ctk.BooleanVar(
            value=False
        )

        ctk.CTkCheckBox(
            self,
            text="Intermitente",
            variable=self.intermittent
        ).pack(
            anchor="w",
            padx=20,
            pady=10
        )

        # ------------------------
        # CPUs
        # ------------------------

        cpu_frame = ctk.CTkFrame(
            self
        )

        cpu_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        total_cpus = os.cpu_count()
        linhas_por_coluna = 5

        for i in range(total_cpus):

            var = ctk.BooleanVar()

            self.core_vars.append(var)

            coluna = i // linhas_por_coluna
            linha = i % linhas_por_coluna

            checkbox = ctk.CTkCheckBox(
                cpu_frame,
                text=f"CPU {i}",
                variable=var
            )

            checkbox.grid(
                row=linha,
                column=coluna,
                padx=10,
                pady=3,
                sticky="w"
            )

        # ------------------------
        # Selecionar/Limpar
        # ------------------------

        buttons_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        buttons_frame.pack(
            fill="x",
            padx=20,
            pady=(0, 10)
        )

        ctk.CTkButton(
            buttons_frame,
            text="Selecionar Todos",
            command=self.select_all
        ).pack(
            side="left",
            expand=True,
            padx=5
        )

        ctk.CTkButton(
            buttons_frame,
            text="Limpar Todos",
            command=self.clear_all
        ).pack(
            side="left",
            expand=True,
            padx=5
        )

        # ------------------------
        # Controle
        # ------------------------

        ctk.CTkButton(
            self,
            text="Iniciar",
            command=self.start_test
        ).pack(
            fill="x",
            padx=20,
            pady=5
        )

        ctk.CTkButton(
            self,
            text="Parar",
            command=self.manager.stop
        ).pack(
            fill="x",
            padx=20,
            pady=(0, 15)
        )

    def start_test(self):

        cores = [

            i

            for i, var in enumerate(
                self.core_vars
            )

            if var.get()
        ]

        duration = None

        if self.duration.get().strip():

            duration = int(
                self.duration.get()
            )

        self.manager.start(
            cores=cores,
            mode=self.mode.get(),
            load=int(
                self.load_slider.get()
            ),
            duration=duration,
            intermittent=self.intermittent.get(),
            run_time=float(
                self.run_time.get() or 5
            ),
            sleep_time=float(
                self.sleep_time.get() or 5
            )
        )