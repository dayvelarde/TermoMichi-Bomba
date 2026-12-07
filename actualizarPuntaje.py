# Función - Actualización de puntaje por recolección de pescados
def actualizarPuntaje(posicionJugador, pescados, puntaje, puntosPorPescado=100):
    # Comprueba si el jugador está sobre una casilla con pescado
    if posicionJugador in pescados:
        # Retira el pescado recolectado de la lista de disponibles
        pescados.remove(posicionJugador)
        # Suma los puntos correspondientes al puntaje acumulado
        puntaje += puntosPorPescado

    # Devuelve el puntaje actualizado (o sin cambios si no recolectó pescado)
    return puntaje
