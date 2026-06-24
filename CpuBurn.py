import tkinter as tk
from tkinter import ttk, messagebox
from multiprocessing import Process
import os
import psutil
import math

processes = []
cpu_vars = []


def burn_cpu_loop():
    while True:
        pass


def burn_cpu_factorial():
    while True:
        math.factorial(100000)


def burn_cpu_sqrt():
    while True:
        for i in range(1, 100000):
            math.sqrt(i)


def burn_cpu_primes():
    n = 2

    while True:
        primo = True

        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                primo = False
                break

        n += 1


def get_burn_function():
    modo = stress_type.get()

    if modo == "Loop puro":
        return burn_cpu_loop

    if modo == "Fatorial":
        return burn_cpu_factorial

    if modo == "Raiz quadrada":
        return burn_cpu_sqrt

    if modo == "Números primos":
        return burn_cpu_primes

    return burn_cpu_loop

def select_all(self):

    for var in self.core_vars:
        var.set(True)


def clear_all(self):

    for var in self.core_vars:
        var.set(False)

def start_test():
    global processes

    if processes:
        messagebox.showwarning(
            "Aviso",
            "O teste já está em execução."
        )
        return

    selected_cores = [
        i for i, var in enumerate(cpu_vars)
        if var.get()
    ]

    if not selected_cores:
        messagebox.showerror(
            "Erro",
            "Selecione pelo menos um núcleo."
        )
        return

    burn_function = get_burn_function()

    try:
        for core in selected_cores:
            p = Process(target=burn_function)
            p.start()

            psutil.Process(p.pid).cpu_affinity([core])

            processes.append(p)

        messagebox.showinfo(
            "Sucesso",
            f"Stress test iniciado em {len(selected_cores)} núcleo(s)."
        )

    except Exception as e:
        messagebox.showerror(
            "Erro",
            str(e)
        )


def stop_test():
    global processes

    for p in processes:
        try:
            p.terminate()
            p.join(timeout=1)
        except:
            pass

    processes.clear()

    messagebox.showinfo(
        "Parado",
        "Stress test encerrado."
    )


def select_all():
    for var in cpu_vars:
        var.set(True)


def clear_all():
    for var in cpu_vars:
        var.set(False)


if __name__ == "__main__":

    root = tk.Tk()
    root.title("CPU Burn - Lucas G. Devigili e Arthur H. Damann")
    root.geometry("450x550")
    root.resizable(False, False)

    total_cores = os.cpu_count()

    title = tk.Label(
        root,
        text=f"CPUs detectadas: {total_cores}",
        font=("Arial", 12, "bold")
    )
    title.pack(pady=10)

    frame_stress = tk.LabelFrame(
        root,
        text="Tipo de carga"
    )
    frame_stress.pack(
        padx=10,
        pady=5,
        fill="x"
    )

    stress_type = tk.StringVar(value="Loop puro")

    modos = [
        "Loop puro",
        "Fatorial",
        "Raiz quadrada",
        "Números primos"
    ]

    for modo in modos:
        tk.Radiobutton(
            frame_stress,
            text=modo,
            value=modo,
            variable=stress_type
        ).pack(anchor="w", padx=10)

    frame_cpu = tk.LabelFrame(
        root,
        text="Selecione os núcleos"
    )
    frame_cpu.pack(
        padx=10,
        pady=10,
        fill="both",
        expand=True
    )

    for i in range(total_cores):
        var = tk.BooleanVar(value=False)
        cpu_vars.append(var)

        tk.Checkbutton(
            frame_cpu,
            text=f"CPU {i}",
            variable=var
        ).pack(anchor="w", padx=10)

    frame_buttons = tk.Frame(root)
    frame_buttons.pack(pady=10)

    ttk.Button(
        frame_buttons,
        text="Selecionar Todos",
        command=select_all
    ).grid(row=0, column=0, padx=5)

    ttk.Button(
        frame_buttons,
        text="Limpar",
        command=clear_all
    ).grid(row=0, column=1, padx=5)

    ttk.Button(
        root,
        text="Iniciar Stress Test",
        command=start_test
    ).pack(pady=5)

    ttk.Button(
        root,
        text="Parar Stress Test",
        command=stop_test
    ).pack(pady=5)

    root.mainloop()