def validar_dni(dni):
    """Valida formato de DNI."""
    return len(dni) == 8 and dni.isdigit()

def validar_telefono(telefono):
    """Valida formato de teléfono."""
    return len(telefono) == 9 and telefono.isdigit()

def existe_dni(dni_array, dni, cantidad):
    """Verifica si DNI existe."""
    for i in range(cantidad):
        if dni_array[i] == dni:
            return True
    return False

def existe_telefono(telefono_array, telefono, cantidad):
    """Verifica si teléfono existe."""
    for i in range(cantidad):
        if telefono_array[i] == telefono:
            return True
    return False

def ingresar_dni(dni_array, cantidad):
    """Ingresa DNI con validación completa."""
    while True:
        dni = input("Ingrese DNI (8 dígitos): ")
        
        if not validar_dni(dni):
            print("ERROR: El DNI debe tener exactamente 8 dígitos numéricos.")
        elif existe_dni(dni_array, dni, cantidad):
            print("ERROR: El DNI ya está registrado.")
        else:
            return dni

def ingresar_telefono(telefono_array, cantidad):
    """Ingresa teléfono con validación completa."""
    while True:
        telefono = input("Ingrese Teléfono (9 dígitos): ")
        
        if not validar_telefono(telefono):
            print("ERROR: El teléfono debe tener exactamente 9 dígitos numéricos.")
        elif existe_telefono(telefono_array, telefono, cantidad):
            print("ERROR: El teléfono ya está registrado.")
        else:
            return telefono

def registrar_cliente(dni, nombres, telefono, contador):
    """Registra un nuevo cliente."""
    print(f"\n========== REGISTRO DE CLIENTE {contador + 1} ==========")
    
    # Ingresar DNI
    dni_nuevo = ingresar_dni(dni, contador)
    
    # Ingresar Teléfono
    telefono_nuevo = ingresar_telefono(telefono, contador)
    
    # Ingresar Nombres
    while True:
        nombres_nuevo = input("Ingrese Nombres completos: ").strip()
        if nombres_nuevo:
            break
        print("ERROR: El nombre no puede estar vacío.")
    
    # Guardar datos
    dni[contador] = dni_nuevo
    telefono[contador] = telefono_nuevo
    nombres[contador] = nombres_nuevo
    
    print("\n? Cliente registrado exitosamente.")
    return contador + 1

def buscar_cliente(dni_array, nombres_array, telefono_array, cantidad):
    """Busca y muestra información de un cliente por DNI."""
    if cantidad == 0:
        print("\nNo hay clientes registrados.")
        return
    
    dni_buscar = input("\nIngrese DNI a buscar: ")
    
    for i in range(cantidad):
        if dni_array[i] == dni_buscar:
            print("\n" + "=" * 55)
            print("CLIENTE ENCONTRADO")
            print("=" * 55)
            print(f"DNI:\t\t{dni_array[i]}")
            print(f"Nombres:\t{nombres_array[i]}")
            print(f"Teléfono:\t{telefono_array[i]}")
            print("=" * 55)
            return
    
    print("\nERROR: Cliente no encontrado.")

def listar_clientes(dni, nombres, telefono, contador):
    """Lista todos los clientes registrados."""
    if contador == 0:
        print("\nNo hay clientes registrados.")
        return
    
    print("\n" + "=" * 70)
    print("\t\t\tCLIENTES REGISTRADOS")
    print("=" * 70)
    print("N°\tDNI\t\tNombres\t\t\t\tTeléfono")
    print("-" * 70)
    
    for i in range(contador):
        print(f"{i + 1}\t{dni[i]}\t{nombres[i]}\t\t{telefono[i]}")
    
    print("=" * 70)
    print(f"Total de clientes registrados: {contador} de 10")
    print("=" * 70)

def eliminar_cliente(dni_array, nombres_array, telefono_array, cantidad):
    """Elimina un cliente del sistema."""
    if cantidad == 0:
        print("\nNo hay clientes registrados.")
        return cantidad
    
    dni_buscar = input("\nIngrese DNI del cliente a eliminar: ")
    
    posicion = -1
    for i in range(cantidad):
        if dni_array[i] == dni_buscar:
            posicion = i
            break
    
    if posicion == -1:
        print("\nERROR: Cliente no encontrado.")
        return cantidad
    
    # Confirmar eliminación
    print(f"\nCliente encontrado: {nombres_array[posicion]}")
    confirmacion = input("¿Está seguro de eliminar este cliente? (S/N): ").upper()
    
    if confirmacion != "S":
        print("\nOperación cancelada.")
        return cantidad
    
    # Desplazar elementos
    for j in range(posicion, cantidad - 1):
        dni_array[j] = dni_array[j + 1]
        nombres_array[j] = nombres_array[j + 1]
        telefono_array[j] = telefono_array[j + 1]
    
    print("\n? Cliente eliminado exitosamente.")
    return cantidad - 1

def mostrar_menu():
    """Muestra el menú principal."""
    print("\n" + "=" * 50)
    print("\tSISTEMA DE GESTIÓN DE CLIENTES")
    print("=" * 50)
    print("1. Registrar nuevo cliente")
    print("2. Buscar cliente por DNI")
    print("3. Listar todos los clientes")
    print("4. Eliminar cliente")
    print("5. Salir")
    print("=" * 50)

def main():
    dni = [""] * 10
    nombres = [""] * 10
    telefono = [""] * 10
    contador = 0
    
    while True:
        mostrar_menu()
        
        try:
            opcion = input("Seleccione una opción: ")
            
            if opcion == "1":
                if contador < 10:
                    contador = registrar_cliente(dni, nombres, telefono, contador)
                else:
                    print("\nERROR: Se alcanzó el límite máximo de clientes (10).")
            
            elif opcion == "2":
                buscar_cliente(dni, nombres, telefono, contador)
            
            elif opcion == "3":
                listar_clientes(dni, nombres, telefono, contador)
            
            elif opcion == "4":
                contador = eliminar_cliente(dni, nombres, telefono, contador)
            
            elif opcion == "5":
                print("\n¡Gracias por usar el sistema!")
                print("Saliendo...")
                break
            
            else:
                print("\nERROR: Opción inválida. Intente nuevamente.")
        
        except Exception as e:
            print(f"\nERROR: {e}")
            print("Intente nuevamente.")

if __name__ == "__main__":
    main()