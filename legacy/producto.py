class Producto:
    def __init__(self, nombre_recibido, precio_recibido, stock_recibido):
        self.nombre = nombre_recibido
        self.precio_cents = precio_recibido
        self.stock = stock_recibido

    def precio_formateado(self):
        euros = self.precio_cents // 100
        centimos = self.precio_cents % 100
        return f"{euros},{centimos:02d} €"
    
    def estado(self):
        if self.stock == 1:
            return "¡Última unidad!"
        if self.stock == 0:
            return "Agotado"
        return f"Disponible: {self.stock} uds."
    
    def linea_catalogo(self):
        return f"{self.nombre} - {self.precio_formateado()} - {self.estado()}"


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



#print(camiseta.linea_catalogo())
#print(pantalon.linea_catalogo())
#print(zapatillas.linea_catalogo())

