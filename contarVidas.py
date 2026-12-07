import time

# Función - Contador de vidas tras movimiento y colisión con bombas
def contarVidas(posicionJugador, bombas, vidas):  # [Cambio: recibe colision_detectada o calcula de forma compatible con colisionDeBomba]
    colisionDeBomba = posicionJugador in bombas # True = coincide con bomba, False = sin colisión

    if colisionDeBomba:
        if vidas > 0:
            vidas -= 1
            if vidas > 0:
                print("Una vida menos")
            else:
                print("Perdiste ya no tienes vidas")
        else:
            print("Perdiste ya no tienes vidas")

    return vidas, colisionDeBomba
