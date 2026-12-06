# Función - Detección de colisión con bomba
def colisionDeBomba(posicionJugador, bombas):
    # Verifica si la coordenada actual del jugador coincide con alguna bomba activa
    if posicionJugador in bombas:
        # Elimina la bomba detonada de la lista para que no vuelva a activarse
        bombas.remove(posicionJugador)
        # Indica que hubo colisión con una bomba
        return True

    # Indica que no hubo colisión en esta posición
    return False
