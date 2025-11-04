def buscar_estudiante(estudiantes, nombre):
    """Busca un estudiante y retorna su posición."""
    for i in range(len(estudiantes)):
        if estudiantes[i] == nombre:
            return i
    return -1

def validar_promedio():
    """Valida que el promedio esté entre 0 y 20."""
    while True:
        try:
            promedio = float(input("Ingrese el nuevo promedio (0-20): "))
            if 0 <= promedio <= 20:
                return promedio
            else:
                print("ERROR: El promedio debe estar entre 0 y 20.")
                print()
        except ValueError:
            print("ERROR: Ingrese un número válido.")
            print()

def main():
    # Declaración e inicialización de arreglos
    estudiante = ["Juan", "María", "Pedro", "Ana", "Luis"]
    promedio = [15.5, 17.0, 12.5, 18.5, 14.0]
    
    print("=" * 50)
    print("\tMODIFICACIÓN DE PROMEDIOS")
    print("=" * 50)
    
    # Mostrar estudiantes disponibles
    print("Estudiantes registrados:")
    for i in range(5):
        print(f"{i + 1}. {estudiante[i]} - Promedio: {promedio[i]}")
    print()
    
    # Buscar estudiante
    nombre_buscar = input("Ingrese el nombre del estudiante a buscar: ")
    
    posicion = buscar_estudiante(estudiante, nombre_buscar)
    
    if posicion != -1:
        print(f"Estudiante encontrado: {estudiante[posicion]}")
        print(f"Promedio actual: {promedio[posicion]}")
        print()
        
        # Ingresar nuevo promedio con validación
        nuevo_promedio = validar_promedio()
        
        promedio[posicion] = nuevo_promedio
        print()
        print("Promedio modificado exitosamente.")
        
        # Mostrar datos actualizados
        print()
        print("=" * 50)
        print("\tDATOS ACTUALIZADOS")
        print("=" * 50)
        
        for i in range(5):
            print(f"{i + 1}. {estudiante[i]} - Promedio: {promedio[i]}")
    else:
        print("ERROR: Estudiante no encontrado.")
    
    print("=" * 50)

if __name__ == "__main__":
    main()