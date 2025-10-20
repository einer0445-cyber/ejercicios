menu = {
    "Salchipapa": 5000,
    "Hamburguesa": 5500,
    "Perro caliente": 4500,
    "Pastel de pollo": 3000,
    "Empanada": 1000,
    "Papa rellena": 1500,
    
}
print(" Menu del dia ")
for plato, precio in menu.items():
    print( plato, "$" , precio)

total = 0

while True:
    pedido= input("escribe el plato que quieres: ").lower()
    if pedido == "salir":
        break
    elif pedido in menu:
        total = total + menu[pedido]
        print(pedido, "agregado, total a pagar es :", total)
    else:
        print("ese plato no esta en el menu")

    print("Monto total es", total)
    print("Gracias por su compra")