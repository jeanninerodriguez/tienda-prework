from legacy.modelos import Producto

camiseta = Producto("Camiseta básica", 1599, 0)
pantalon = Producto("Pantalon básica", 2098, 1)
zapatillas = Producto("Zapatillas deportivas", 2999, 20)
taza = Producto("Taza", 5, 0)

inventario = []
inventario.append(camiseta)
inventario.append(pantalon)
inventario.append(zapatillas)
inventario.append(taza)

for articulo in inventario:
    stock = articulo.stock
    if stock == 0:
        print(articulo.linea_catalogo())

