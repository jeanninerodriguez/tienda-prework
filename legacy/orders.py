from legacy.modelos import StockInsuficiente
from app import validaciones


def place_order(lineas):
    totales = {}
    for producto, cantidad in lineas:
        if not validaciones.es_cantidad_valida(cantidad):
            raise ValueError(f"Cantidad no válida debe ser un entero mayor que 0, recibí: {cantidad}")
        totales[producto] = totales.get(producto, 0) + cantidad
    for producto, total in totales.items():
        if total > producto.stock:
            raise StockInsuficiente(f"Stock insuficiente para {producto.nombre}: Solicitó {total} y solo hay {producto.stock}")
    for producto, cantidad in lineas:
        producto.sell(cantidad)