edad=int(input("Introduce tu edad: "))
carnet=input("¿Tienes carnet de conducir? (S/N): ")
socio=input("¿Tienes tarjeta de socio? (S/N): ")

carnet=carnet.upper()
socio=socio.upper()

if edad >= 18 and (carnet == "S" or socio == "S"):
    print("Puede alquilar la bicicleta")
elif edad < 18:
    print("No puede alquilar: edad insuficiente")
else:
    print("No puede alquilar: no cumple los requisitos adicionales")