estudiante = ["Juan", "Maria", "Pedro", "Ana", "Luis"]
promedio = [15.5, 17.0, 12.5, 18.5, 14.0]
cantidad = 5

print("=" * 50)
print("ELIMINACION DE ESTUDIANTES")
print("=" * 50)

print("Estudiantes:")
for i in range(cantidad):
    print(str(i + 1) + ". " + estudiante[i] + " - " + str(promedio[i]))
print()

nombre = input("Ingrese nombre del estudiante a eliminar: ")

encontrado = False
posicion = -1

for i in range(cantidad):
    if estudiante[i] == nombre:
        encontrado = True
        posicion = i
        break

if encontrado:
    print("Estudiante encontrado: " + estudiante[posicion])
    
    for j in range(posicion, cantidad - 1):
        estudiante[j] = estudiante[j + 1]
        promedio[j] = promedio[j + 1]
    
    cantidad = cantidad - 1
    print("Estudiante eliminado")
    
    print()
    print("ESTUDIANTES RESTANTES:")
    if cantidad > 0:
        for i in range(cantidad):
            print(str(i + 1) + ". " + estudiante[i] + " - " + str(promedio[i]))
    else:
        print("No hay estudiantes")
else:
    print("ERROR: Estudiante no encontrado")

print("=" * 50)