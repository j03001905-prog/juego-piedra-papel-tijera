
# Juego de Piedra, Papel o Tijera

import random

print("Bienvenido a Piedra, Papel o Tijera")

opciones = ["piedra", "papel", "tijera"]

# Repetir el juego
while True:

    jugador = input("\nElige piedra, papel o tijera: ").lower()

    computadora = random.choice(opciones)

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

    # Preguntar si quiere jugar otra vez
    repetir = input("\n¿Quieres jugar otra vez? si/no: ").lower()

    if repetir != "si":
        print("Gracias por jugar")
        break
