from os import system as limptela
limptela("cls")

# print("Olá, bem vindo(a) ao SENAI de Sertãozniho")

# print("Digite uma opção abaixo para ser atendido:")
# print("\t1 - Secretaria")
# print("\t2 - Supervisão")
# print("\t3 - Estacionamento")
# print("\t4 - Mercadorias")

"""
Simulador Avançado de Carregamento
----------------------------------
Recursos:
- Barra de progresso animada
- Velocidade variável e realista
- ETA (tempo estimado)
- Spinner dinâmico
- Threads para renderização suave
- Suporte a múltiplas tarefas
- Percentual com easing
- Logs coloridos
- Código estruturado em padrão senior

Requisitos:
pip install rich

Autor: ChatGPT
"""

"""
╔══════════════════════════════════════════════════════════════╗
║                ULTRA LOADING EXPERIENCE v5                 ║
║          Simulação Cinematográfica Profissional            ║
╚══════════════════════════════════════════════════════════════╝

RECURSOS:
✔ Interface AAA estilo hacker/cyberpunk
✔ Partículas digitais
✔ CPU/RAM fake em tempo real
✔ Multi-threading
✔ Efeito Matrix
✔ Boot de sistema
✔ Logs dinâmicos
✔ Velocidade procedural
✔ Barras avançadas
✔ Cores RGB
✔ HUD futurista
✔ Som fake textual
✔ Arquitetura senior-level

INSTALAR:
pip install rich

EXECUTAR:
python ultra_loader.py
"""

import random
import threading
import time
from datetime import datetime

from rich.align import Align
from rich.console import Console, Group
from rich.layout import Layout
from rich.live import Live
from rich.panel import Panel
from rich.progress import (
    BarColumn,
    Progress,
    SpinnerColumn,
    TaskProgressColumn,
    TextColumn,
)
from rich.table import Table
from rich.text import Text

console = Console()

# ============================================================
# CONFIG
# ============================================================

SYSTEM_NAME = "QUANTUM-X CORE"
VERSION = "5.8.1"
AUTHOR = "Cyber Dynamic Systems"

# ============================================================
# GLOBAL STATS
# ============================================================

cpu_usage = 0
ram_usage = 0
network_speed = 0
temperature = 0
system_logs = []

# ============================================================
# EFFECTS
# ============================================================


def generate_logs():
    logs = [
        "Decrypting quantum signatures...",
        "Synchronizing neural matrix...",
        "Allocating encrypted memory blocks...",
        "Injecting AI runtime...",
        "Compiling cybernetic modules...",
        "Connecting to distributed nodes...",
        "Loading GPU shaders...",
        "Bypassing entropy locks...",
        "Rebuilding packet structures...",
        "Authenticating secure channels...",
        "Rendering holographic interface...",
        "Executing kernel bootstrap...",
        "Launching deep-core services...",
    ]

    while True:
        if len(system_logs) > 12:
            system_logs.pop(0)

        timestamp = datetime.now().strftime("%H:%M:%S")

        msg = f"[cyan]{timestamp}[/]  [green]INFO[/]  {random.choice(logs)}"

        system_logs.append(msg)

        time.sleep(random.uniform(0.4, 1.2))


def fluctuate_stats():
    global cpu_usage, ram_usage, network_speed, temperature

    while True:
        cpu_usage = random.randint(15, 98)
        ram_usage = random.randint(20, 96)
        network_speed = random.randint(10, 999)
        temperature = random.randint(40, 90)

        time.sleep(0.8)


# ============================================================
# LOADING TASKS
# ============================================================

tasks_data = [
    ("Quantum Engine", 120),
    ("Neural Network", 100),
    ("Cyber Security", 140),
    ("GPU Renderer", 110),
    ("Distributed Cache", 90),
    ("AI Runtime", 150),
]

# ============================================================
# MATRIX EFFECT
# ============================================================


def matrix_line(width=40):
    chars = "01アイウエオカキクケコサシスセソ"
    return "".join(random.choice(chars) for _ in range(width))


# ============================================================
# UI BUILDERS
# ============================================================


def build_header():
    title = Text()
    title.append("◤ ", style="bold bright_magenta")
    title.append(SYSTEM_NAME, style="bold bright_cyan")
    title.append(" ◢", style="bold bright_magenta")

    subtitle = Text(
        f"Version {VERSION}  •  {AUTHOR}",
        style="bright_black",
    )

    return Panel(
        Align.center(Group(title, subtitle)),
        border_style="bright_blue",
    )


def build_stats():
    table = Table.grid(expand=True)

    table.add_column(justify="center")
    table.add_column(justify="center")
    table.add_column(justify="center")
    table.add_column(justify="center")

    table.add_row(
        f"[cyan]CPU[/]\n[bold]{cpu_usage}%[/]",
        f"[green]RAM[/]\n[bold]{ram_usage}%[/]",
        f"[yellow]NET[/]\n[bold]{network_speed} MB/s[/]",
        f"[red]TEMP[/]\n[bold]{temperature}°C[/]",
    )

    return Panel(table, title="SYSTEM METRICS", border_style="cyan")


def build_logs():
    rendered_logs = "\n".join(system_logs[-10:])

    return Panel(
        rendered_logs,
        title="LIVE SYSTEM LOGS",
        border_style="green",
        height=14,
    )


def build_matrix():
    matrix = "\n".join(matrix_line() for _ in range(12))

    return Panel(
        f"[green]{matrix}[/]",
        title="MATRIX STREAM",
        border_style="green",
    )


# ============================================================
# MAIN APP
# ============================================================


class UltraLoader:
    def __init__(self):
        self.progress = Progress(
            SpinnerColumn(style="bright_cyan"),
            TextColumn("[bold white]{task.description}"),
            BarColumn(
                complete_style="bright_magenta",
                finished_style="bright_green",
                pulse_style="bright_blue",
            ),
            TaskProgressColumn(),
            TextColumn("[cyan]{task.completed:.0f}/{task.total}"),
        )

        self.task_ids = []

        for name, total in tasks_data:
            task = self.progress.add_task(name, total=total)
            self.task_ids.append(task)

    def update_tasks(self):
        while not self.progress.finished:
            for task_id in self.task_ids:
                advance = random.uniform(0.3, 3.5)

                # desaceleração realista no final
                task = self.progress.tasks[task_id]

                remaining = task.total - task.completed

                if remaining < 20:
                    advance *= 0.3

                self.progress.update(task_id, advance=advance)

            time.sleep(0.05)

    def build_layout(self):
        layout = Layout()

        layout.split_column(
            Layout(name="header", size=5),
            Layout(name="main"),
            Layout(name="footer", size=15),
        )

        layout["main"].split_row(
            Layout(name="left"),
            Layout(name="right"),
        )

        layout["left"].split_column(
            Layout(name="progress"),
            Layout(name="stats"),
        )

        layout["right"].split_column(
            Layout(name="matrix"),
            Layout(name="logs"),
        )

        layout["header"].update(build_header())

        layout["progress"].update(
            Panel(
                self.progress,
                title="INITIALIZATION PROGRESS",
                border_style="magenta",
            )
        )

        layout["stats"].update(build_stats())
        layout["matrix"].update(build_matrix())
        layout["logs"].update(build_logs())

        layout["footer"].update(
            Panel(
                Align.center(
                    "[bold bright_green]SYSTEM BOOT SEQUENCE ACTIVE[/]"
                ),
                border_style="bright_green",
            )
        )

        return layout

    def run(self):
        # threads
        threading.Thread(target=generate_logs, daemon=True).start()
        threading.Thread(target=fluctuate_stats, daemon=True).start()

        worker = threading.Thread(target=self.update_tasks)
        worker.start()

        with Live(
            self.build_layout(),
            refresh_per_second=30,
            screen=True,
        ) as live:

            while not self.progress.finished:
                live.update(self.build_layout())
                time.sleep(0.03)

        console.clear()

        console.print(
            Panel.fit(
                "[bold bright_green]"
                "✔ QUANTUM SYSTEM INITIALIZED SUCCESSFULLY ✔",
                border_style="bright_green",
            )
        )


# ============================================================
# START
# ============================================================

if __name__ == "__main__":
    UltraLoader().run()