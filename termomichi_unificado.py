import time


# Función - Actualización de puntaje por recolección de pescados
def actualizarPuntaje(posicionJugador, pescados, puntaje, puntosPorPescado=100):
    if posicionJugador in pescados:
        pescados.remove(posicionJugador)
        puntaje += puntosPorPescado
    return puntaje


# Función - Detección de colisión con bomba fija
def colisionDeBomba(posicionJugador, bombas):
    if posicionJugador in bombas:
        bombas.remove(posicionJugador)
        return True
    return False


# Función - Contador de vidas tras movimiento y colisión con bombas
def contarVidas(hubo_colision, vidas):
    if hubo_colision:
        if vidas > 0:
            vidas -= 1
            if vidas > 0:
                print(f"¡Bomba! Te queda(n) {vidas} vida(s).")
            else:
                print("Perdiste, ya no tienes vidas.")
        else:
            print("Perdiste, ya no tienes vidas.")
    return vidas


# Función 9 - Dimensiones del tablero
def dimensionesDelTablero():
    dimensiones = [10, 15]
    entrada = [9, 0]
    salida = [0, 14]
    tablero = [
        [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 2],  # fila 1
        [0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0],  # fila 2
        [0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0],  # fila 3
        [1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0],  # fila 4
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],  # fila 5
        [0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1],  # fila 6
        [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],  # fila 7
        [1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],  # fila 8
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],  # fila 9
        [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]   # fila 10
    ]  # 0 = camino libre, 1 = pared, 2 = salida
    return dimensiones, entrada, salida, tablero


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

    return finPartida  # True = partida terminada, False = continúa el juego


def bienvenida():
    print("¡Bienvenido a TermoMichiboomba :D !")
    input("Estas listo para iniciar el juego? (Presiona Enter para continuar)")


def nivel(numero_nivel=1):
    print(f"Nivel {numero_nivel}")


def tiempo(tiempo_restante):
    print(f"Tiempo restante: {tiempo_restante} s")
    if tiempo_restante > 0:
        time.sleep(1)
        return tiempo(tiempo_restante - 1)  # operacion: modificar (decremeta en 1)
    return tiempo_restante


# Función posicion del jugador
# Recibe 4 datos: la posicion actual [fila, columna], la direccion, las dimensiones y la matriz del tablero.
def posicionJugador(posicion_actual, movimiento, dimensiones, tablero):
    # Posiciones del gato (fila, columna)
    fila = posicion_actual[0]
    columna = posicion_actual[1]

    # Establecemos el limite total de filas (10) y columnas (15).
    total_filas = dimensiones[0]
    total_columnas = dimensiones[1]

    # Posicion tentativa segun el movimiento elegido.
    if movimiento == "arriba":
        nueva_fila = fila - 1
        nueva_columna = columna
    elif movimiento == "abajo":
        nueva_fila = fila + 1
        nueva_columna = columna
    elif movimiento == "izquierda":
        nueva_fila = fila
        nueva_columna = columna - 1
    elif movimiento == "derecha":
        nueva_fila = fila
        nueva_columna = columna + 1
    else:
        print("Movimiento no válido. Usa: arriba, abajo, izquierda o derecha.")
        return posicion_actual

    # Verificamos que la nueva posicion pertenezca a las dimensiones del tablero
    if 0 <= nueva_fila < total_filas and 0 <= nueva_columna < total_columnas:
        # Verificar que en la matriz la casilla no sea una pared (1).
        if tablero[nueva_fila][nueva_columna] != 1:
            # Si es 0 (libre) o 2 (salida), actualizamos y devolvemos la nueva posicion.
            return [nueva_fila, nueva_columna]
        else:
            # Si es 1 (pared), avisamos y devolvemos la posicion original.
            print("Hay una pared, no puedes pasar.")
            return posicion_actual
    else:
        # Si se intento salir de los bordes de 10x15, devolvemos la posicion original.
        print("No puedes salirte del tablero.")
        return posicion_actual


def mostrarTablero(tablero, posicion_actual, bombas, pescados, salida):
    for f in range(len(tablero)):
        fila_str = []
        for c in range(len(tablero[f])):
            coord = [f, c]
            if coord == posicion_actual:
                fila_str.append("M")
            elif coord == salida:
                fila_str.append("S")
            elif coord in bombas:
                fila_str.append("B")
            elif coord in pescados:
                fila_str.append("P")
            elif tablero[f][c] == 1:
                fila_str.append("#")
            else:
                fila_str.append(".")
        print(" ".join(fila_str))


def jugar_termomichi():
    bienvenida()
    nivel(1)

    dimensiones, entrada, salida, tablero = dimensionesDelTablero()
    posicion_actual = entrada[:]
    bombas = [[8, 2], [4, 4], [2, 8]]
    pescados = [[8, 4], [4, 2], [2, 10]]
    puntaje = 0
    vidas = 3
    tiempo_restante = 60

    partida_terminada = False

    while not partida_terminada:
        print(f"\nPosición: {posicion_actual} | Vidas: {vidas} | Puntaje: {puntaje} | Peces restantes: {len(pescados)} | Tiempo: {tiempo_restante}s")
        mostrarTablero(tablero, posicion_actual, bombas, pescados, salida)

        movimiento = input("Movimiento (arriba / abajo / izquierda / derecha / salir): ").strip().lower()
        if movimiento in ("salir", "q"):
            print("Saliendo del juego...")
            break

        posicion_actual = posicionJugador(posicion_actual, movimiento, dimensiones, tablero)
        tiempo_restante = max(0, tiempo_restante - 2)

        hubo_bomba = colisionDeBomba(posicion_actual, bombas)
        vidas = contarVidas(hubo_bomba, vidas)

        puntaje = actualizarPuntaje(posicion_actual, pescados, puntaje)

        partida_terminada = verificarFinPartida(
            posicion_actual,
            salida,
            vidas,
            tiempo_restante,
            len(pescados)
        )

    print(f"Puntaje final: {puntaje}")


if __name__ == "__main__":
    jugar_termomichi()