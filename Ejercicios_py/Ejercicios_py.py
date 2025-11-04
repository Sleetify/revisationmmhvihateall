def main():
    # Declaración e inicialización de arreglos
    precio_producto = [12.50, 15.60, 20.40, 13.80, 16.0]
    cantidad = [20, 40, 35, 30, 25]
    total = [0] * 5
    
    # Cálculo de totales
    for i in range(5):
        total[i] = precio_producto[i] * cantidad[i]
    
    # Mostrar resultados
    print("=" * 50)
    print("\tREPORTE DE VENTAS")
    print("=" * 50)
    print("Índice\tPrecio\t\tCantidad\tTotal")
    print("-" * 50)
    
    for i in range(5):
        print(f"{i}\t{precio_producto[i]}\t\t{cantidad[i]}\t\t{total[i]}")
    
    print("=" * 50)

if __name__ == "__main__":
    main()