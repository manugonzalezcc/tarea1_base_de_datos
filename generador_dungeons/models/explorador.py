class Explorador:
    def __init__(self, vida=5, inventario=None, posicion_actual=(0, 0), mapa=None):
        self.vida = vida
        self.inventario = inventario if inventario is not None else []
        self.posicion_actual = posicion_actual
        self.mapa = mapa

    def recibir_danhio(self, cantidad):
        self.vida -= cantidad
        if self.vida < 0:
            self.vida = 0

    @property
    def esta_vivo(self):
        return self.vida > 0

    def mover(self, direccion: str) -> bool:
        if not self.mapa:
            return False
        habitacion_actual = self.mapa.habitaciones.get(self.posicion_actual)
        if not habitacion_actual:
            return False
        if direccion in habitacion_actual.conexiones:
            nueva_habitacion = habitacion_actual.conexiones[direccion]
            self.posicion_actual = (nueva_habitacion.x, nueva_habitacion.y)
            return True
        return False

    def obtener_habitaciones_adyacentes(self) -> list[str]:
        if not self.mapa:
            return []
        habitacion_actual = self.mapa.habitaciones.get(self.posicion_actual)
        if not habitacion_actual:
            return []
        return list(habitacion_actual.conexiones.keys())

    def explorar_habitacion(self) -> str:
        if not self.mapa:
            return "No hay mapa asignado."
        habitacion_actual = self.mapa.habitaciones.get(self.posicion_actual)
        if not habitacion_actual:
            return "No hay habitación en la posición actual."
        habitacion_actual.visitada = True
        if habitacion_actual.contenido:
            return f"Encuentras: {habitacion_actual.contenido}"
        else:
            return "La habitación está vacía."

    def to_dict(self):
        return {
            "vida": self.vida,
            "inventario": [obj.__dict__ for obj in self.inventario],  
            "posicion_actual": self.posicion_actual,
        }

    @classmethod
    def from_dict(cls, data, mapa):
        from generador_dungeons.models.objeto import Objeto
        inventario = [Objeto(**obj) for obj in data.get("inventario", [])]
        return cls(
            vida=data.get("vida", 5),
            inventario=inventario,
            posicion_actual=tuple(data.get("posicion_actual", (0, 0))),
            mapa=mapa
        )