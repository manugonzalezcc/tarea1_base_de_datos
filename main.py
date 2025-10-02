from generador_dungeons.models.habitacion import Habitacion
from generador_dungeons.models.mapa import Mapa
from generador_dungeons.models.explorador import Explorador
from generador_dungeons.serializacion import guardar_partida, cargar_partida
from generador_dungeons.visualizador import Visualizador


def main():
    ancho, alto = 4, 4
    mapa = Mapa(ancho, alto)

    # Crear habitaciones y agregarlas al mapa
    id_counter = 1
    habitacion_inicial_coords = None  # Inicializar la variable antes del bucle
    for x in range(ancho):
        for y in range(alto):
            inicial = (x == 0 and y == 0)  # Esquina superior izquierda como inicial
            habitacion = Habitacion(id_counter, x, y, inicial=inicial)
            mapa.agregar_habitacion(habitacion)
            if inicial:
                habitacion_inicial_coords = (x, y)
            id_counter += 1

    # Establecer la habitación inicial después de agregar todas las habitaciones
    if habitacion_inicial_coords is not None:
        mapa.habitacion_inicial = mapa.habitaciones[habitacion_inicial_coords]
    else:
        raise ValueError("No se encontró la habitación inicial. Verifique la lógica de inicialización.")

    # Conectar habitaciones (conexiones básicas)
    for x in range(ancho):
        for y in range(alto):
            h = mapa.habitaciones[(x, y)]
            if (x, y+1) in mapa.habitaciones:
                h.conexiones['sur'] = mapa.habitaciones[(x, y+1)]
            if (x, y-1) in mapa.habitaciones:
                h.conexiones['norte'] = mapa.habitaciones[(x, y-1)]
            if (x+1, y) in mapa.habitaciones:
                h.conexiones['este'] = mapa.habitaciones[(x+1, y)]
            if (x-1, y) in mapa.habitaciones:
                h.conexiones['oeste'] = mapa.habitaciones[(x-1, y)]

    # Distribuir contenido automáticamente
    mapa.colocar_contenido()

    # Crear el explorador en la habitación inicial
    explorador = Explorador(mapa=mapa, posicion_actual=(mapa.habitacion_inicial.x, mapa.habitacion_inicial.y))

    # Mostrar el contenido de todas las habitaciones
    print("Mapa generado:")
    for coord, habitacion in mapa.habitaciones.items():
        tipo = habitacion.contenido.tipo if habitacion.contenido else "vacía"
        print(f"({habitacion.x}, {habitacion.y}): {tipo}")

    # Explorar la habitación inicial
    print("\nExplorando habitación inicial:")
    print(explorador.explorar_habitacion())

    # Mostrar estadísticas del mapa
    print("\nEstadísticas del mapa:")
    print(mapa.obtener_estadisticas_mapa())

    # Guardar partida
    guardar_partida(mapa, explorador, "partida.json")
    mapa_cargado, explorador_cargado = cargar_partida("partida.json")
    print("Partida cargada correctamente:", mapa_cargado, explorador_cargado)

    # Mostrar mapa completo
    Visualizador.mostrar_mapa_completo(mapa)

    # Mostrar habitación actual
    Visualizador.mostrar_habitacion_actual(explorador)

    # Mostrar minimapa
    Visualizador.mostrar_minimapa(explorador)

    # Mostrar estado del explorador
    Visualizador.mostrar_estado_explorador(explorador)

if __name__ == "__main__":
    main()