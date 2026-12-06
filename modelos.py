class Producto:
    def __init__(self, nombre_recibido, precio_recibido, stock_recibido, peso_recibido=None):
        if not isinstance(precio_recibido, int) or precio_recibido <= 0:
            raise ValueError(f"Precio no válido: debe ser un entero en céntimos positivo, recibí: {precio_recibido}")
        if peso_recibido is not None and (not isinstance(peso_recibido, int) or peso_recibido <= 0):
            raise ValueError(f"Peso recibido no válido: debe ser un entero en gramos positivo, recibí: {peso_recibido}")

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