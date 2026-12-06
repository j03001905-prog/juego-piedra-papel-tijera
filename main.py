
# Juego de Piedra, Papel o Tijera

import random

print("Bienvenido a Piedra, Papel o Tijera")

print("1. Piedra")
print("2. Papel")
print("3. Tijera")

# El jugador escoge una opcion
jugador = input("Escribe tu opcion: ")

# La computadora escoge al azar
opciones = ["piedra", "papel", "tijera"]
computadora = random.choice(opciones)

# Mostrar las elecciones
print("Tu elegiste:", jugador)
print("La computadora eligio:", computadora)

print("Fin de la primera prueba")
