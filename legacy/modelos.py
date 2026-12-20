from app import validaciones

class StockInsuficiente(Exception):
    pass

class Producto:
    def __init__(self, nombre_recibido, precio_recibido, stock_recibido=0, peso_recibido=None):
        if  not validaciones.es_precio_valido(precio_recibido):
            raise ValueError(f"Precio no válido: debe ser un entero en céntimos positivo, recibí: {precio_recibido}")
        if not validaciones.es_peso_valido(peso_recibido):
            raise ValueError(f"Peso no válido: debe ser un entero en gramos positivo, recibí: {peso_recibido}")
        if not validaciones.es_stock_valido(stock_recibido):
            raise ValueError(f"Stock no válido: debe ser un entero mayor o igual que 0, recibí: {stock_recibido}")

        self.nombre = nombre_recibido
        self.precio_cents = precio_recibido
        self.stock = stock_recibido
        self.peso_gramos = peso_recibido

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

    def sell(self, cantidad):
        if not validaciones.es_cantidad_valida(cantidad):
            raise ValueError(f"Cantidad no válida debe ser un entero mayor que 0, recibí: {cantidad}")
        if cantidad > self.stock:
            raise StockInsuficiente(f"Stock insuficiente: Solicitó {cantidad} y solo hay {self.stock}")
        self.stock -= cantidad
         