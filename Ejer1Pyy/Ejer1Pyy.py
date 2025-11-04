def main():
    
    precios= [12.50, 15.60, 20.40, 13.80, 16.0]
    cantidad = [20, 40, 35, 30, 25]
    total = [0] * len(precios)
    
    for i in range(len(precios)):
        total[i] = precios[i] * cantidad[i]
    
    print("Precio\tCant\tTotal")
    
    for i in range(len(precios)):
        print(f"{precios[i]}\t{cantidad[i]}\t{total[i]}")

main()
