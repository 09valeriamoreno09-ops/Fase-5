# Matriz de frutas
# [Código, Nombre, Stock Actual, Stock Mínimo]

inventario_frutas = [
    ["F001", "Manzanas", 20, 30],
    ["F002", "Bananas", 50, 40],
    ["F003", "Naranjas", 10, 25],
    ["F004", "Uvas", 15, 15],
    ["F005", "Peras", 5, 12]
]

# Función para calcular cuánto pedir
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar pedidos
print("INVENTARIO DE FRUTAS\n")

for fruta in inventario_frutas:

    codigo = fruta[0]
    nombre = fruta[1]
    stock_actual = fruta[2]
    stock_minimo = fruta[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print(f"Fruta: {nombre}")
    print(f"Código: {codigo}")
    print(f"Stock actual: {stock_actual}")
    print(f"Stock mínimo: {stock_minimo}")
    print(f"Cantidad a pedir: {cantidad_pedir}\n")
