#Función 9- Dimensiones del tablero
def dimensionesDelTablero():
    dimensiones = [10, 15]
    entrada = [9, 0]
    salida = [0, 14]
    tablero = [ 
        [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 2], #fila 1
        [0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0], #fila 2
        [0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0], #fila 3
        [1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0], #fila 4
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0], #fila 5
        [0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1], #fila 6
        [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0], #fila 7
        [1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0], #fila 8
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], #fila 9
        [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]  #fila 10
    ] # 0 = camino libre, 1= pared, 2= salida
    return dimensiones, entrada, salida, tablero