codigo=input("Introduce un código:")
codigo=codigo.strip()
mayusculas=codigo.upper()
minusculas=codigo.lower()
longitud=len(codigo)
guion=codigo.count("-")

if "tec" in codigo.upper():
    contiene="SI"
else:
    contiene="NO"
if codigo[-2]=="25":
    coleccion="SI"
else:
    coleccion="NO"

print("Mayúsculas: ", mayusculas, "/ Minúsculas: ", minusculas, "/ Caracteres: ", longitud, "/ Guiones: ", guion, "/ Contiene TEC: ", contiene, "/ Colección 2025: ", coleccion)

#el tec y coelccion mal