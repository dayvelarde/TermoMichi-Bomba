import time

def bienvenida():
  print("¡Bienvenido a TermoMichiboomba :D !")
  input("Estas listo para iniciar el juego? (Presiona Enter para continuar)")


def nivel():
  print("Nivel 1")


def tiempo(tiempo_restante):
  print(f"Tiempo restante: {tiempo_restante} s")
  if tiempo_restante > 0:
    time.sleep(1)
    return tiempo(tiempo_restante - 1 )  # operacion: modificar (decremeta en 1)
  return tiempo_restante


# [Cambio: se retiraron las llamadas sueltas bienvenida(), nivel() y tiempo(60) del nivel superior para que solo se ejecuten desde el bucle principal]
