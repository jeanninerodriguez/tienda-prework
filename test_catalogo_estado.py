from modelos import Producto
from catalogo import calcular_estado

def crear_catalogo_prueba():
    return Producto("Pantalon básica", 2098, 1)

def test_venta_resta_stock():
    articulo=crear_catalogo_prueba()
    articulo.stock -= 1
    assert articulo.stock == 0


def test_pantalon_es_ultima_unidad():
    articulo=crear_catalogo_prueba()
    estado=calcular_estado(articulo.stock)
    assert estado == "¡Última unidad!"
