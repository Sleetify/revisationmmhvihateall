dni = [""] * 10
nombres = [""] * 10
telefono = [""] * 10
contador = 0

print("=" * 50)
print("SISTEMA DE GESTION DE CLIENTES")
print("=" * 50)

while contador < 10:
    print("--- Cliente " + str(contador + 1) + " ---")
    
    dni_valido = False
    while not dni_valido:
        dni_nuevo = input("Ingrese DNI (8 digitos): ")
        
        if len(dni_nuevo) != 8:
            print("ERROR: DNI debe tener 8 digitos")
            continue
        
        existe = False
        for i in range(contador):
            if dni[i] == dni_nuevo:
                existe = True
                break
        
        if existe:
            print("ERROR: DNI ya registrado")
        else:
            dni_valido = True
    
    tel_valido = False
    while not tel_valido:
        tel_nuevo = input("Ingrese Telefono (9 digitos): ")
        
        if len(tel_nuevo) != 9:
            print("ERROR: Telefono debe tener 9 digitos")
            continue
        
        existe = False
        for i in range(contador):
            if telefono[i] == tel_nuevo:
                existe = True
                break
        
        if existe:
            print("ERROR: Telefono ya registrado")
        else:
            tel_valido = True
    
    nom_nuevo = input("Ingrese Nombres: ")
    
    dni[contador] = dni_nuevo
    telefono[contador] = tel_nuevo
    nombres[contador] = nom_nuevo
    contador = contador + 1
    
    print("Cliente registrado")
    print()
    
    if contador < 10:
        continuar = input("Registrar otro? (S/N): ")
        print()
        if continuar.upper() != "S":
            break

print("=" * 50)
print("CLIENTES REGISTRADOS")
print("=" * 50)
print("DNI\t\tNombres\t\t\tTelefono")
print("-" * 50)

for i in range(contador):
    print(dni[i] + "\t" + nombres[i] + "\t\t" + telefono[i])

print("=" * 50)
print("Total: " + str(contador))
print("=" * 50)