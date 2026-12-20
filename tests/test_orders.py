import pytest
from legacy.modelos import Producto, StockInsuficiente
from legacy.orders import place_order         # todavía no existe: este será el rojo


@pytest.fixture
def pantalon_stock_cinco():
    return Producto("Pantalon", 2099, 5)            # pantalón con stock 5


@pytest.fixture
def zapatillas_stock_uno():
    return Producto("Zapatillas deportivas", 1090, 1)           # zapatillas con stock 1


def test_pedido_sin_stock_no_descuenta_nada(pantalon_stock_cinco, zapatillas_stock_uno):
    lineas = [(pantalon_stock_cinco, 2), (zapatillas_stock_uno, 3)]
    with pytest.raises(StockInsuficiente):
        place_order(lineas)
    assert pantalon_stock_cinco.stock == 5
    assert zapatillas_stock_uno.stock == 1

def test_mismo_producto_dos_veces_no_descuenta_nada(pantalon_stock_cinco):
    lineas = [(pantalon_stock_cinco, 3), (pantalon_stock_cinco, 3)]
    with pytest.raises(StockInsuficiente):
        place_order(lineas)
    assert pantalon_stock_cinco.stock == 5

def test_pedido_valido_descuenta_todo (pantalon_stock_cinco, zapatillas_stock_uno):
    lineas = [(pantalon_stock_cinco, 2), (zapatillas_stock_uno, 1)]
    place_order(lineas)
    assert pantalon_stock_cinco.stock == 3
    assert zapatillas_stock_uno.stock == 0