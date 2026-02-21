

import random


numero_secreto = random.randint(1,100)
can_intentos = 0
cant_max_intentos = 5
adivinado = False

print("bienvenido al mejor juego de adivinanza")

while not adivinado and can_intentos < cant_max_intentos:
    entrada = input("introduce el numero del 1 al 99: ")
    numero = int(entrada)
    if numero == numero_secreto:
        print("felicidades acabaste de adivinar el numero")
        adivinado = True 
    elif numero < numero_secreto:
        print("El numero es mayor al ingresado")
    else:
        print("El numero es menor al ingresado")

    can_intentos += 1

if not can_intentos < cant_max_intentos:
    print("Game over")