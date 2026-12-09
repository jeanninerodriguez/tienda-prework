import pytest
from modelos import Producto, StockInsuficiente


def test_stock_decimal_lanza_error():
    with pytest.raises(ValueError):
        Producto("Taza", 1250, 2.5)
    
def test_stock_borde_negativo_lanza_error():
    with pytest.raises(ValueError):
        Producto("Taza", 1250, -1)

def test_stock_texto_lanza_error():
    with pytest.raises(ValueError):
        Producto("Taza", 1250, "tres")

def test_stock_borde_valido_se_guarda():
    producto = Producto("Taza", 1250, 0)
    assert producto.stock == 0

def test_stock_valido_se_guarda():
    producto = Producto("Taza", 1250, 5)
    assert producto.stock == 5

def test_stock_sin_valor_se_guarda():
    producto = Producto("Taza", 1250)
    assert producto.stock == 0

@pytest.fixture
def zapatillas_stock_cinco():
    return Producto("Zapatillas deportivas", 1090, 5)

def test_zapatilla_normal_sell(zapatillas_stock_cinco):
    zapatillas_stock_cinco.sell(2)
    assert zapatillas_stock_cinco.stock == 3

def test_zapatilla_stock_exacto_sell(zapatillas_stock_cinco):
    zapatillas_stock_cinco.sell(5)
    assert zapatillas_stock_cinco.stock == 0

def test_zapatilla_mayor_que_stock_sell(zapatillas_stock_cinco):
    with pytest.raises(StockInsuficiente):
        zapatillas_stock_cinco.sell(8)
    assert zapatillas_stock_cinco.stock == 5

def test_zapatilla_valor_negativo_sell(zapatillas_stock_cinco):
    with pytest.raises(ValueError):
        zapatillas_stock_cinco.sell(-1)
    assert zapatillas_stock_cinco.stock == 5
