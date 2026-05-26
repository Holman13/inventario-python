# ======================================================
# Programa: Control de Inventario y Reabastecimiento
# Curso: Fundamentos de Programación
# Autor: Tu nombre
# ======================================================

# Matriz de artículos:
# [Código, Nombre, Stock Actual, Stock Mínimo]

inventario = [
    ["A001", "Teclado", 5, 10],
    ["A002", "Mouse", 12, 10],
    ["A003", "Monitor", 2, 5],
    ["A004", "Impresora", 8, 8],
    ["A005", "USB", 1, 6]
]


def calcular_pedido(stock_actual, stock_minimo):
    """
    Calcula la cantidad que debe solicitarse
    para reabastecer el inventario.
    """

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


print("========================================")
print("   LISTA DE REABASTECIMIENTO")
print("========================================")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print(f"\nCódigo: {codigo}")
    print(f"Artículo: {nombre}")
    print(f"Stock actual: {stock_actual}")
    print(f"Stock mínimo: {stock_minimo}")
    print(f"Cantidad a pedir: {cantidad_pedir}")
        