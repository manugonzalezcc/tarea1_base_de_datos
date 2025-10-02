import json
import yaml

from generador_dungeons.models.objeto import Objeto
from generador_dungeons.models.habitacion import Habitacion
from generador_dungeons.models.mapa import Mapa
from generador_dungeons.models.explorador import Explorador
from generador_dungeons.models.contenido import Tesoro, Monstruo, Jefe


def guardar_partida(mapa, explorador, nombre_archivo):
    data = {
        "nombre": "Dungeon v0.0.7",
        "mapa": mapa.to_dict(),
        "explorador": explorador.to_dict()
    }
    if nombre_archivo.endswith(".yaml") or nombre_archivo.endswith(".yml"):
        with open(nombre_archivo, "w", encoding="utf-8") as f:
            yaml.dump(data, f, allow_unicode=True)
    else:
        with open(nombre_archivo, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)


def cargar_partida(nombre_archivo):
    from generador_dungeons.models.mapa import Mapa
    from generador_dungeons.models.explorador import Explorador
    if nombre_archivo.endswith(".yaml") or nombre_archivo.endswith(".yml"):
        with open(nombre_archivo, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
    else:
        with open(nombre_archivo, "r", encoding="utf-8") as f:
            data = json.load(f)
    mapa = Mapa.from_dict(data["mapa"])
    explorador = Explorador.from_dict(data["explorador"], mapa)
    return mapa, explorador