# Función - Verificación de fin de partida
def verificarFinPartida(posicionJugador, salida, vidas, tiempo, peces):
    finPartida = False
    enSalida = posicionJugador == salida
    cumpleCondiciones = (vidas != 0) and (tiempo != 0) and (peces == 0)

    # Comprueba victoria al llegar a la salida cumpliendo las condiciones
    if enSalida and cumpleCondiciones:
        finPartida = True
        print("Felicidades completaste el nivel")
    # Comprueba pérdida por falta de vidas o tiempo
    elif vidas == 0 or tiempo == 0:
        finPartida = True
        print("Has perdido el nivel")

    return finPartida # True = partida terminada, False = continúa el juego
