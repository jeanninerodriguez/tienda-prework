import pytest
from modelos import Producto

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