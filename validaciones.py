def es_precio_valido(precio):
    return isinstance(precio, int) and precio > 0

def es_peso_valido(peso):
    return peso is None or (isinstance(peso, int) and peso > 0)