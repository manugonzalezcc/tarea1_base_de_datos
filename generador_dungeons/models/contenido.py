from abc import ABC, abstractmethod
import random

from generador_dungeons.models.objeto import Objeto


class ContenidoHabitacion(ABC):
    @property
    @abstractmethod
    def descripcion(self) -> str:
        pass

    @property
    @abstractmethod
    def tipo(self) -> str:
        pass

    @abstractmethod
    def interactuar(self, explorador) -> str:
        pass


class Tesoro(ContenidoHabitacion):
    def __init__(self, recompensa: Objeto):
        self.recompensa = recompensa
        self._recogido = False

    @property
    def descripcion(self) -> str:
        return f"Un tesoro: {self.recompensa.nombre}"

    @property
    def tipo(self) -> str:
        return "tesoro"

    def interactuar(self, explorador) -> str:
        if self._recogido:
            return "Ya recogiste este tesoro."
        explorador.inventario.append(self.recompensa)
        self._recogido = True
        return f"¡Has recogido el tesoro: {self.recompensa.nombre}!"

    def __str__(self):
        return self.descripcion

    def to_dict(self):
        return {
            "recompensa": self.recompensa.__dict__ 
        }

    @classmethod
    def from_dict(cls, data):
        from generador_dungeons.models.objeto import Objeto
        recompensa = Objeto(**data["recompensa"])
        return cls(recompensa)


class Monstruo(ContenidoHabitacion):
    def __init__(self, nombre: str, vida: int, ataque: int):
        self.nombre = nombre
        self.vida = vida
        self.ataque = ataque

    @property
    def descripcion(self) -> str:
        return f"Un monstruo llamado {self.nombre} con {self.vida} de vida y {self.ataque} de ataque."

    @property
    def tipo(self) -> str:
        return "monstruo"

    def interactuar(self, explorador) -> str:
        resultado = []
        while self.vida > 0 and explorador.esta_vivo:
            accion = random.choice(["explorador", "monstruo"])
            if accion == "explorador":
                self.vida -= 1  # El explorador ataca
                resultado.append(f"Atacas al monstruo {self.nombre}. Vida restante del monstruo: {self.vida}")
            else:
                explorador.recibir_dano(self.ataque)
                resultado.append(f"El monstruo {self.nombre} te ataca. Tu vida: {explorador.vida}")
        if self.vida <= 0:
            resultado.append(f"¡Has derrotado al monstruo {self.nombre}!")
        elif not explorador.esta_vivo:
            resultado.append("¡El monstruo te ha derrotado!")
        return "\n".join(resultado)

    def __str__(self):
        return self.descripcion

    def to_dict(self):
        return {
            "nombre": self.nombre,
            "vida": self.vida,
            "ataque": self.ataque
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            nombre=data["nombre"],
            vida=data["vida"],
            ataque=data["ataque"]
        )


class Jefe(Monstruo):
    def __init__(self, nombre: str, vida: int, ataque: int, recompensa_especial: Objeto):
        super().__init__(nombre, vida, ataque)
        self.recompensa_especial = recompensa_especial

    @property
    def descripcion(self) -> str:
        return f"¡Un jefe temible llamado {self.nombre} con {self.vida} de vida y {self.ataque} de ataque!"

    @property
    def tipo(self) -> str:
        return "jefe"

    def interactuar(self, explorador) -> str:
        import random
        resultado = []
        recompensa_doble = random.choice([True, False])
        while self.vida > 0 and explorador.esta_vivo:
            accion = random.choices(["explorador", "jefe"], weights=[0.3, 0.7])[0]
            if accion == "explorador":
                self.vida -= 1
                resultado.append(f"Atacas al jefe {self.nombre}. Vida restante: {self.vida}")
            else:
                explorador.recibir_dano(self.ataque)
                resultado.append(f"El jefe {self.nombre} te ataca. Tu vida: {explorador.vida}")
        if self.vida <= 0:
            if recompensa_doble:
                explorador.inventario.append(self.recompensa_especial)
                explorador.inventario.append(self.recompensa_especial)
                resultado.append(f"¡Has derrotado al jefe {self.nombre} y obtienes el doble de {self.recompensa_especial.nombre}!")
            else:
                explorador.inventario.append(self.recompensa_especial)
                resultado.append(f"¡Has derrotado al jefe {self.nombre} y obtienes {self.recompensa_especial.nombre}!")
        elif not explorador.esta_vivo:
            resultado.append("¡El jefe te ha derrotado!")
        return "\n".join(resultado)

    def to_dict(self):
        return {
            "nombre": self.nombre,
            "vida": self.vida,
            "ataque": self.ataque,
            "recompensa_especial": self.recompensa_especial.__dict__ 
        }

    @classmethod
    def from_dict(cls, data):
        from generador_dungeons.models.objeto import Objeto
        recompensa_especial = Objeto(**data["recompensa_especial"])
        return cls(
            nombre=data["nombre"],
            vida=data["vida"],
            ataque=data["ataque"],
            recompensa_especial=recompensa_especial
        )


class Evento(ContenidoHabitacion):
    def __init__(self, nombre, descripcion, efecto):
        self._nombre = nombre
        self._descripcion = descripcion
        self.efecto = efecto 

    @property
    def descripcion(self):
        return self._descripcion

    @property
    def tipo(self):
        return "evento"

    def interactuar(self, explorador):
        if callable(self.efecto):
            return self.efecto(explorador)
        return self.efecto

    def to_dict(self):
        return {
            "nombre": self._nombre,
            "descripcion": self._descripcion,
            "efecto": self.efecto.__name__ if callable(self.efecto) else self.efecto
        }

    @classmethod
    def from_dict(cls, data):
        from generador_dungeons.models.contenido import bonificacion, trampa, fuente, portal
        efectos = {
            "bonificacion": bonificacion,
            "trampa": trampa,
            "fuente": fuente,
            "portal": portal
        }
        efecto = efectos.get(data["efecto"], data["efecto"])
        return cls(data["nombre"], data["descripcion"], efecto)


def bonificacion(explorador):
    explorador.vida += 2
    return "¡Recibes una bonificación temporal de vida (+2)!"


def trampa(explorador):
    explorador.recibir_danhio(2)
    return "¡Caíste en una trampa! Pierdes 2 de vida."


def fuente(explorador):
    explorador.vida += 3
    return "¡Una fuente mágica te cura 3 de vida!"


def portal(explorador):
    import random
    coords = random.choice(list(explorador.mapa.habitaciones.keys()))
    explorador.posicion_actual = coords
    return f"¡Un portal te teletransporta a {coords}!"