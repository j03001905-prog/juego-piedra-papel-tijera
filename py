
# Juego de Piedra, Papel o Tijera

import random

print("Bienvenido a Piedra, Papel o Tijera")

# Opciones del juego
opciones = ["piedra", "papel", "tijera"]

# El jugador elige
jugador = input("Elige piedra, papel o tijera: ").lower()

# La computadora elige al azar
computadora = random.choice(opciones)

# Mostrar las elecciones
print("Tu elegiste:", jugador)
print("La computadora eligio:", computadora)

# Comparar las elecciones
if jugador not in opciones:
    print("Opcion no valida")

elif jugador == computadora:
    print("Es un empate")

elif jugador == "piedra" and computadora == "tijera":
    print("¡Ganaste!")

elif jugador == "papel" and computadora == "piedra":
    print("¡Ganaste!")

elif jugador == "tijera" and computadora == "papel":
    print("¡Ganaste!")

else:
    print("Perdiste")
