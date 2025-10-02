import random
from typing import Optional
from generador_dungeons.models.contenido import Monstruo, Tesoro, Jefe, Evento, bonificacion, trampa, fuente, portal
from generador_dungeons.models.objeto import Objeto
from generador_dungeons.models.habitacion import Habitacion

class Mapa:
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto
        self.habitaciones = {}  
        self.habitacion_inicial: Optional[Habitacion] = None

    def agregar_habitacion(self, habitacion):
        clave = (habitacion.x, habitacion.y)
        self.habitaciones[clave] = habitacion

    def colocar_contenido(self):
        habitaciones = [h for h in self.habitaciones.values() if not h.inicial]
        total = len(habitaciones)

        # Calcular cantidades
        n_monstruos = max(1, int(total * random.uniform(0.2, 0.3)))
        n_tesoros = max(1, int(total * random.uniform(0.15, 0.25)))
        n_eventos = max(1, int(total * random.uniform(0.05, 0.1)))

        random.shuffle(habitaciones)

        # Asignar jefe a una esquina
        esquinas = [(0, 0), (0, self.alto-1), (self.ancho-1, 0), (self.ancho-1, self.alto-1)]
        esquina_disponible = [h for h in habitaciones if (h.x, h.y) in esquinas]
        if esquina_disponible:
            habitacion_jefe = esquina_disponible[0]
            habitacion_jefe.contenido = Jefe(
                nombre="Dragón",
                vida=8,
                ataque=3,
                recompensa_especial=Objeto("Corona legendaria", 500, "Una corona de gran poder")
            )
            habitaciones.remove(habitacion_jefe)
        else:
            habitacion_jefe = None

        # Asignar monstruos
        for h in habitaciones[:n_monstruos]:
            dist = self.distancia_manhattan(h.x, h.y, self.habitacion_inicial.x, self.habitacion_inicial.y)
            vida = 3 + dist // 2
            ataque = 1 + dist // 4
            h.contenido = Monstruo("Goblin", vida=vida, ataque=ataque)

        # Asignar tesoros
        for h in habitaciones[n_monstruos:n_monstruos + n_tesoros]:
            dist = self.distancia_manhattan(h.x, h.y, self.habitacion_inicial.x, self.habitacion_inicial.y)
            valor = 50 + dist * 10
            h.contenido = Tesoro(Objeto("Oro", valor, "Monedas de oro"))

        eventos = [
            Evento("Bonificación", "Bonificación temporal", bonificacion),
            Evento("Trampa", "Trampa peligrosa", trampa),
            Evento("Fuente", "Fuente curativa", fuente),
            Evento("Portal", "Portal misterioso", portal)
        ]
        # Asignar eventos
        for h in habitaciones[n_monstruos + n_tesoros : n_monstruos + n_tesoros + n_eventos]:
            h.contenido = random.choice(eventos)

        # El resto quedan vacías

    def distancia_manhattan(self, x1, y1, x2, y2):
        return abs(x1 - x2) + abs(y1 - y2)

    def obtener_estadisticas_mapa(self) -> dict[str, int | float | dict[str, int]]:
        total_habitaciones = len(self.habitaciones)
        distribucion = {}
        total_conexiones = 0

        for habitacion in self.habitaciones.values():
            tipo = habitacion.contenido.tipo if habitacion.contenido else "vacía"
            distribucion[tipo] = distribucion.get(tipo, 0) + 1
            total_conexiones += len(habitacion.conexiones)

        promedio_conexiones = total_conexiones / total_habitaciones if total_habitaciones else 0

        return {
            "total_habitaciones": total_habitaciones,
            "distribucion_contenido": distribucion,
            "promedio_conexiones": promedio_conexiones
        }

    def to_dict(self):
        return {
            "ancho": self.ancho,
            "alto": self.alto,
            "habitaciones": {str(k): v.to_dict() for k, v in self.habitaciones.items()},
            "habitacion_inicial": (self.habitacion_inicial.x, self.habitacion_inicial.y) if self.habitacion_inicial else None
        }

    @classmethod
    def from_dict(cls, data):
        from generador_dungeons.models.habitacion import Habitacion
        mapa = cls(data["ancho"], data["alto"])
        for k, v in data["habitaciones"].items():
            x, y = eval(k)
            habitacion = Habitacion.from_dict(v)
            mapa.habitaciones[(x, y)] = habitacion
        for h in mapa.habitaciones.values():
            h.conexiones = {dir: mapa.habitaciones[tuple(coord)] for dir, coord in h.conexiones.items()}
        if data["habitacion_inicial"]:
            mapa.habitacion_inicial = mapa.habitaciones[tuple(data["habitacion_inicial"])]
        return mapa
