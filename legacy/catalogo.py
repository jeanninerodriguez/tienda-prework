catalogo = [
    {
        "id": 1,
        "nombre": "Camiseta básica",
        "precio_cents": 1599,  # En céntimos (int)
        "categoria": "Ropa Mujer",
        "stock": 0
    },
        {
        "id": 2,
        "nombre": "Pantalon básica",
        "precio_cents": 2098,  # En céntimos (int)
        "categoria": "Ropa Mujer",
        "stock": 1
    },
        {
        "id": 3,
        "nombre": "Zapatillas deportivas",
        "precio_cents": 2999,  # En céntimos (int)
        "categoria": "Calzado",
        "stock": 20
    },
        {
        "id": 4,
        "nombre": "Taza",
        "precio_cents": 5,  # En céntimos (int)
        "categoria": "Cocina",
        "stock": 30
    },
        {
        "id": 5,
        "nombre": "Peluche de Oso",
        "precio_cents": 350,  # En céntimos (int)
        "categoria": "Juguetes",
        "stock": -3
    }
]

class ProductoNoEncontrado(Exception):
    pass
class PrecioNoValido(Exception):
    pass


def formatear_precio(precio_cents):
    if not isinstance(precio_cents, int):
        raise PrecioNoValido(f"Precio no válido: debe ser un entero en céntimos, recibí: {precio_cents}")
    if precio_cents >= 0:
        euros=precio_cents//100
        centimos=precio_cents%100
        return f"{euros},{centimos:02d} €"
    raise PrecioNoValido(f"Precio no válido: {precio_cents}")
def calcular_estado(stock):
    if stock == 1:
        return "¡Última unidad!"
    if stock == 0:
        return "Agotado"
    estado = f"Disponible: {stock} uds."
    return estado
def buscar_producto(id_buscado):
    for cada_producto in catalogo:
        id_producto = cada_producto['id']
        if id_buscado == id_producto:
            return cada_producto
    raise ProductoNoEncontrado(f"No existe el producto con id {id_buscado}")

if __name__ == "__main__":
    try:
        producto = buscar_producto(99)
        print(producto)
    except ProductoNoEncontrado as error:
        print(f"404: {error}")

    try:
        precio = formatear_precio("1599")
        print(precio)
    except PrecioNoValido as error:
        print(f"500: {error}")


# print ( len(catalogo) )
# print (catalogo[0]["nombre"])
# print (catalogo[-1]["nombre"])
# (catalogo[1]["stock"])-=1
# print (catalogo[1]["stock"])
# precio_texto=f"{(catalogo[3]['precio_cents'])//100},{(catalogo[3]['precio_cents'])%100:02d} €"
# print (precio_texto)
# categorias = set()
# for cada_producto in catalogo:
#    stock = cada_producto['stock']
#    if stock < 0:
#        error=f"{cada_producto['nombre']} tiene stock {stock}"
#        print(f"⚠ Dato inválido: {error}")
#        continue
#    categorias.add(cada_producto["categoria"])
#    estado= calcular_estado(stock)
#    precio = formatear_precio(cada_producto["precio_cents"])
#    print (f"{cada_producto['nombre']} - {precio} ({estado})")
# print(categorias)
# print(formatear_precio(5))



