estudiante = ["Juan", "Maria", "Pedro", "Auna", "Luis"]
promedio = [15.5, 17.0, 12.5, 18.5, 14.0]

print("=" * 50)
print("MODIFICACION DE PROMEDIOS")
print("=" * 50)

print("Estudiantes:")
for i in range(5):
    print(str(i + 1) + ". " + estudiante[i] + " - " + str(promedio[i]))
print()

nombre = input("Ingrese nombre del estudiante: ")

encontrado = False
posicion = -1

for i in range(5):
    if estudiante[i] == nombre:
        encontrado = True
        posicion = i
        break

if encontrado:
    print("Estudiante encontrado: " + estudiante[posicion])
    print("Promedio actual: " + str(promedio[posicion]))
    
    valido = False
    while not valido:
        nuevo = float(input("Nuevo promedio (0-20): "))
        
        if nuevo >= 0 and nuevo <= 20:
            promedio[posicion] = nuevo
            valido = True
            print("Promedio modificado")
        else:
            print("ERROR: Promedio debe estar entre 0 y 20")
    
    print()
    print("DATOS ACTUALIZADOS:")
    for i in range(5):
        print(str(i + 1) + ". " + estudiante[i] + " - " + str(promedio[i]))
else:
    print("ERROR: Estudiante no encontrado")

print("=" * 50)