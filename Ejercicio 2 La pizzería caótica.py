#Una pizzería quiere calcular el precio final de un pedido.
#Cada pizza cuesta 8 €, y si el cliente pide más de 3 pizzas tiene un descuento del 10%.
def precio_pedido(numero_pizzas):
    precio = numero_pizzas * 8
    if numero_pizzas > 3:
        precio = precio - (precio * 0.1)
    return precio

print(precio_pedido(5))