import pytest
from legacy.modelos import Producto
from legacy.catalogo import calcular_estado


@pytest.fixture
def pantalon_nuevo():
    return Producto("Pantalon básica", 2098, 1)

def test_venta_resta_stock(pantalon_nuevo):
    pantalon_nuevo.stock -= 1
    assert pantalon_nuevo.stock == 0


def test_pantalon_es_ultima_unidad(pantalon_nuevo):
    estado=calcular_estado(pantalon_nuevo.stock)
    assert estado == "¡Última unidad!"
