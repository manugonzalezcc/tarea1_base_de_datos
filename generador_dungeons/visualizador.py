from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

class Visualizador:
    @staticmethod
    def mostrar_mapa_completo(mapa):
        table = Table(title="Mapa Completo")
        for y in range(mapa.alto):
            row = []
            for x in range(mapa.ancho):
                h = mapa.habitaciones.get((x, y))
                if h is None:
                    row.append("[grey] ")
                elif h.inicial:
                    row.append("[bold green]I[/]")
                elif h.contenido:
                    if h.contenido.tipo == "jefe":
                        row.append("[bold red]J[/]")
                    elif h.contenido.tipo == "monstruo":
                        row.append("[red]M[/]")
                    elif h.contenido.tipo == "tesoro":
                        row.append("[yellow]T[/]")
                    else:
                        row.append("[cyan]?[/]")
                else:
                    row.append("[white].[/]")
            table.add_row(*row)
        console.print(table)

    @staticmethod
    def mostrar_habitacion_actual(explorador):
        h = explorador.mapa.habitaciones.get(explorador.posicion_actual)
        if h:
            contenido = h.contenido.descripcion if h.contenido else "Vacía"
            panel = Panel(f"[bold]Habitación ({h.x}, {h.y})[/]\nContenido: {contenido}\nVisitada: {h.visitada}")
            console.print(panel)
        else:
            console.print("[red]No hay habitación en la posición actual.[/]")

    @staticmethod
    def mostrar_minimapa(explorador):
        mapa = explorador.mapa
        table = Table(title="Minimapa (habitaciones visitadas)")
        for y in range(mapa.alto):
            row = []
            for x in range(mapa.ancho):
                h = mapa.habitaciones.get((x, y))
                if h is None:
                    row.append("[grey] ")
                elif (x, y) == explorador.posicion_actual:
                    row.append("[bold green]X[/]")
                elif h.visitada:
                    row.append("[blue]V[/]")
                else:
                    row.append("[white].[/]")
            table.add_row(*row)
        console.print(table)

    @staticmethod
    def mostrar_estado_explorador(explorador):
        inventario = ", ".join([obj.nombre for obj in explorador.inventario]) or "Vacío"
        panel = Panel(
            f"[bold]Vida:[/] {explorador.vida}\n"
            f"[bold]Inventario:[/] {inventario}\n"
            f"[bold]Posición:[/] {explorador.posicion_actual}\n"
        )
        console.print(panel)