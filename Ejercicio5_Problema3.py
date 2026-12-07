
inventario = [
    [101, "Cuaderno", 0, 30],
    [102, "Lápiz", 0, 40],
    [103, "Borrador", 0, 15],
    [104, "Regla", 0, 10],
    [105, "Marcador", 0, 25],
]

print("Artículos del inventario:")
print("Código | Nombre | Stock mínimo")
for articulo in inventario:
    print(articulo[0], "|", articulo[1], "|", articulo[3])


def cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


print("\nIngrese el stock actual de cada artículo:")
for articulo in inventario:
    articulo[2] = int(input("Stock actual de " + articulo[1] + ": "))

print("\nLista de artículos y cantidad a solicitar:")
for articulo in inventario:
    pedir = cantidad_a_pedir(articulo[2], articulo[3])
    print(articulo[1], "->", pedir)