import json

class Habitacion:
    def __init__(self, id, x, y, inicial=False, contenido=None):
        self.id = id
        self.x = x
        self.y = y
        self.inicial = inicial
        self.contenido = contenido
        self.conexiones = {}  
        self.visitada = False

    def __repr__(self):
        return (f"Habitacion(id={self.id}, x={self.x}, y={self.y}, "
                f"inicial={self.inicial}, visitada={self.visitada})")

    def to_dict(self):
        return {
            "id": self.id,
            "x": self.x,
            "y": self.y,
            "inicial": self.inicial,
            "contenido": self.contenido.to_dict() if self.contenido else None,
            "contenido_tipo": self.contenido.tipo if self.contenido else None,
            "conexiones": {k: (v.x, v.y) for k, v in self.conexiones.items()},
            "visitada": self.visitada
        }

    @classmethod
    def from_dict(cls, data):
        contenido = None
        if data.get("contenido") and data.get("contenido_tipo"):
            if data["contenido_tipo"] == "tesoro":
                from generador_dungeons.models.contenido import Tesoro
                contenido = Tesoro.from_dict(data["contenido"])
            elif data["contenido_tipo"] == "monstruo":
                from generador_dungeons.models.contenido import Monstruo
                contenido = Monstruo.from_dict(data["contenido"])
            elif data["contenido_tipo"] == "jefe":
                from generador_dungeons.models.contenido import Jefe
                contenido = Jefe.from_dict(data["contenido"])
            elif data["contenido_tipo"] == "evento":
                from generador_dungeons.models.contenido import Evento
                contenido = Evento.from_dict(data["contenido"])
        h = cls(
            data["id"],
            data["x"],
            data["y"],
            inicial=data["inicial"],
            contenido=contenido
        )
        h.visitada = data.get("visitada", False)
        h.conexiones = data.get("conexiones", {})
        return h

def guardar_partida(mapa, explorador, nombre_archivo):
    with open(nombre_archivo, 'w') as archivo:
        json.dump({
            'mapa': mapa.to_dict(),
            'explorador': explorador.to_dict()
        }, archivo, indent=4)

def cargar_partida(nombre_archivo):
    with open(nombre_archivo, 'r') as archivo:
        datos = json.load(archivo)
        mapa_cargado = [[Habitacion(**hab) for hab in fila] for fila in datos['mapa']]
        explorador_cargado = Habitacion(**datos['explorador'])
        return mapa_cargado, explorador_cargado


mapa = Habitacion(1, 0, 0, inicial=True)
explorador = Habitacion(2, 1, 1)

