# Tienda · Prework del Máster de Product Engineering

## Qué es
Proyecto de práctica del prework del Máster de Product Engineering & IA de Evolve. Modela el catálogo de una tienda online: productos con precio y stock, validación de datos y venta de unidades. Lo construyo paso a paso con tests, y sobre esta base irá creciendo la tienda completa del máster.

## Qué incluye
- Modelo `Producto` con validaciones de precio, stock y cantidades.
- Método `sell()` que descuenta stock y rechaza ventas no válidas: cantidades sin sentido (`ValueError`) o mayores que el stock disponible (`StockInsuficiente`).
- Cálculo del estado del catálogo según el stock de cada producto.
- Tests con pytest: fixtures, `parametrize` y desarrollo guiado por tests (TDD).

## Cómo ejecutar los tests
Requisitos: Python 3 y PowerShell (Windows).

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
```

## Estado
- Hecho: modelo `Producto`, validaciones y tests en verde.
- Siguiente: `place_order` (todo o nada) en una rama con su propio PR; después, pedidos con transacciones y Docker.