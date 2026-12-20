# Tienda · Prework del Máster de Product Engineering

## Qué es
Proyecto de práctica del prework del Máster de Product Engineering & IA de Evolve. Modela el catálogo de una tienda online: productos con precio y stock, validación de datos y venta de unidades. Lo construyo paso a paso con tests, y sobre esta base irá creciendo la tienda completa del máster.

## Qué incluye
- Modelo `Producto` con validaciones de precio, stock y cantidades.
- Método `sell()` que descuenta stock y rechaza ventas no válidas: cantidades sin sentido (`ValueError`) o mayores que el stock disponible (`StockInsuficiente`).
- Cálculo del estado del catálogo según el stock de cada producto.
- Tests con pytest: fixtures, `parametrize` y desarrollo guiado por tests (TDD).

## Estructura
```
app/       Código actual: modelos SQLAlchemy y servicios
alembic/   Migraciones de la base de datos
legacy/    Primeras versiones en Python puro, sin base de datos
tests/     Tests con pytest
scripts/   Informe de ventas por línea de comandos
```

Crear la base de datos: `alembic upgrade head`

## Cómo ejecutar los tests
Requisitos: Python 3 y PowerShell (Windows).

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
```

## Estado
- Hecho: modelos `Product` y `PriceHistory` con SQLAlchemy, servicio de cambio de precio, migraciones con Alembic y pedidos de todo o nada.
- Siguiente: Docker con PostgreSQL y API del catálogo.