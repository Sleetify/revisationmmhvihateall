def verificar_producto_existe(productos, nombre, cantidad):
    """Verifica si un producto ya existe en el arreglo."""
    for i in range(cantidad):
        if productos[i] == nombre:
            return True
    return False

def main():
    productos = [""] * 10
    contador = 0
    
    print("=" * 50)
    print("\tREGISTRO DE PRODUCTOS ÚNICOS")
    print("=" * 50)
    print("Ingrese los nombres de 10 productos")
    print()
    
    while contador < 10:
        nombre_producto = input(f"Producto {contador + 1}: ")
        
        # Verificar si el producto ya existe
        if verificar_producto_existe(productos, nombre_producto, contador):
            print("ERROR: El producto ya existe. Ingrese otro nombre.")
            print()
        else:
            productos[contador] = nombre_producto
            contador += 1
            print("Producto registrado exitosamente.")
            print()
    
    # Mostrar todos los productos registrados
    print("=" * 50)
    print("\tPRODUCTOS REGISTRADOS")
    print("=" * 50)
    
    for i in range(10):
        print(f"{i + 1}. {productos[i]}")
    
    print("=" * 50)

if __name__ == "__main__":
    main()