def buscar_estudiante(estudiantes, nombre, cantidad):
    """Busca un estudiante y retorna su posición."""
    for i in range(cantidad):
        if estudiantes[i] == nombre:
            return i
    return -1

def eliminar_estudiante(estudiantes, promedios, posicion, cantidad):
    """Elimina un estudiante desplazando elementos a la izquierda."""
    for j in range(posicion, cantidad - 1):
        estudiantes[j] = estudiantes[j + 1]
        promedios[j] = promedios[j + 1]
    return cantidad - 1

def main():
    # Declaración e inicialización de arreglos
    estudiante = ["Juan", "María", "Pedro", "Ana", "Luis"]
    promedio = [15.5, 17.0, 12.5, 18.5, 14.0]
    cantidad = 5
    
    print("=" * 50)
    print("\tELIMINACIÓN DE ESTUDIANTES")
    print("=" * 50)
    
    # Mostrar estudiantes disponibles
    print("Estudiantes registrados:")
    for i in range(cantidad):
        print(f"{i + 1}. {estudiante[i]} - Promedio: {promedio[i]}")
    print()
    
    # Buscar estudiante
    nombre_buscar = input("Ingrese el nombre del estudiante a eliminar: ")
    
    posicion = buscar_estudiante(estudiante, nombre_buscar, cantidad)
    
    if posicion != -1:
        print(f"Estudiante encontrado: {estudiante[posicion]}")
        print()
        
        # Eliminar estudiante
        cantidad = eliminar_estudiante(estudiante, promedio, posicion, cantidad)
        
        print("Estudiante eliminado exitosamente.")
        
        # Mostrar datos actualizados
        print()
        print("=" * 50)
        print("\tESTUDIANTES RESTANTES")
        print("=" * 50)
        
        if cantidad > 0:
            for i in range(cantidad):
                print(f"{i + 1}. {estudiante[i]} - Promedio: {promedio[i]}")
        else:
            print("No hay estudiantes registrados.")
    else:
        print("ERROR: Estudiante no encontrado.")
    
    print("=" * 50)

if __name__ == "__main__":
    main()