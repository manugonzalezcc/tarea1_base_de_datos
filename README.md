# Tarea 1 - Dungeon Base de Datos

Este proyecto es un generador y explorador de dungeons (mazmorras) en Python, con serialización, visualización en terminal y dificultad escalable.

## Características

- Generación automática de mapas con habitaciones, monstruos, tesoros, jefe y eventos aleatorios.
- Visualización del mapa, minimapa, habitación actual y estado del explorador usando la librería [rich](https://rich.readthedocs.io/).
- Serialización y deserialización del estado completo del juego (mapa y explorador) en formato JSON/YAML.
- Dificultad escalable según la distancia desde la habitación inicial.
- Sistema de eventos aleatorios (bonificaciones, trampas, fuentes, portales).
- Código modular y fácil de mantener.

## Uso

Ejecuta el archivo principal:
```bash
python main.py
```

Verás en la terminal:
- El mapa generado y su distribución de contenidos.
- Estadísticas del mapa.
- Visualización del mapa completo, minimapa, habitación actual y estado del explorador.

Puedes modificar `main.py` para agregar interacción, mover al explorador, explorar habitaciones, guardar/cargar partidas, etc.

## Estructura del proyecto

- `generador_dungeons/models/`: Clases principales del modelo (Habitacion, Mapa, Explorador, Contenidos, etc.)
- `generador_dungeons/visualizador.py`: Visualización del juego en terminal.
- `generador_dungeons/serializacion.py`: Guardado y carga de partidas.
- `main.py`: Punto de entrada y ejemplo de uso.

## Autor

Manuel González  
[https://github.com/manugonzalezcc](https://github.com/manugonzalezcc)
