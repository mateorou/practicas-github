import random

numero=random.randint(1,100)
edad=input("Introduce tu edad: ")

if edad.isdigit():
    edad=int(edad)

    if edad < 1 or edad > 100:
        print("Error: la edad debe estar entre 1 y 100 años")
    else:
        print("Número obtenido:", numero)
        if numero >= 1 and numero <= 10:
            print("¡Premio especial! Entrada gratuita")
        elif numero >= 11 and numero <= 30:
            print("Has conseguido un descuento del 50%")
        elif numero >= 31 and numero <= 60:
            print("Has conseguido un descuento del 20%")
        else:
            print("Lo sentimos, esta vez no has conseguido ningún premio")
else:
    print("Error: la edad introducida no es un número")