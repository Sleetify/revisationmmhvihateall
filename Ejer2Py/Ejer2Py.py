productos = [""] * 10
contador = 0

print("=" * 50)
print("REGISTRO DE PRODUCTOS UNICOS")
print("=" * 50)

while contador < 10:
    nombre = input("Producto " + str(contador + 1) + ": ")
    
    existe = False
    for i in range(contador):
        if productos[i] == nombre:
            existe = True
            break
    
    if existe:
        print("ERROR: El producto ya existe")
    else:
        productos[contador] = nombre
        contador = contador + 1
        print("Producto registrado")
    
    print()

print("=" * 50)
print("PRODUCTOS REGISTRADOS")
print("=" * 50)
for i in range(10):
    print(str(i + 1) + ". " + productos[i])
print("=" * 50)