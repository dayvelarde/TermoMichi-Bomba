# Funcion posicion del jugador
# Recibe 4 datos: la posicion actual [fila, columna], la direccion, las dimensiones y la matriz del tablero.
def posicionJugador(posicion_actual, movimiento, dimensiones, tablero):
    # Posisciones del gato (fila, columna)
    fila = posicion_actual[0]
    columna = posicion_actual[1]
    
    # Establecemos el limite total de filas (10) y columnas (15).
    total_filas = dimensiones[0]
    total_columnas = dimensiones[1]
    
    # posiscion tentativa segun el movimiento elegido.
    if movimiento == "arriba":
        nueva_fila = fila - 1
        nueva_columna = columna
    elif movimiento == "abajo":  # [Cambio: se añadió el movimiento hacia abajo]
        nueva_fila = fila + 1
        nueva_columna = columna
    elif movimiento == "izquierda":
        nueva_fila = fila
        nueva_columna = columna - 1
    elif movimiento == "derecha":
        nueva_fila = fila
        nueva_columna = columna + 1
    else:
        print("Movimiento no válido. Usa: arriba, izquierda o derecha.")  # [Cambio: puedes añadir "abajo" en el mensaje si lo deseas]
        return posicion_actual
    
    # Verificamos que la nueva posicion pertenezca al a las dimensiones del tablero 
    if nueva_fila >= 0 and nueva_fila < total_filas and nueva_columna >= 0 and nueva_columna < total_columnas:
        
        # Verificar que en la matriz que la casilla no sea una pared (1).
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
