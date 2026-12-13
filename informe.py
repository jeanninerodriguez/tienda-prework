import csv
import logging
from collections import defaultdict


RUTA_PEDIDOS = "datos/pedidos.csv"


def leer_pedidos(ruta):
    with open(ruta, encoding="utf-8") as f:
        for n, fila in enumerate(csv.DictReader(f), start=2):
            try:
                fila["cantidad"] = int(fila["cantidad"])
                fila["total_cents"] = int(fila["total_cents"])
            except ValueError:
                logging.error("Fila %d inválida: cantidad o total mal formado", n)
                continue
            yield fila

def resumir(pedidos):
    resumen = defaultdict(lambda: {"unidades": 0, "total_cents": 0})
    for p in pedidos:
        clave = (p["fecha"][:7], p["categoria"])
        resumen[clave]["unidades"] += p["cantidad"]
        resumen[clave]["total_cents"] += p["total_cents"]
    return resumen

if __name__ == "__main__":
    resumen = resumir(leer_pedidos(RUTA_PEDIDOS))
    print(f"{'Mes':<8} {'Categoría':<10} {'Uds':>4} {'Total €':>10}")
    for (mes, categoria), datos in resumen.items():
        euros = datos["total_cents"] / 100
        print(f"{mes:<8} {categoria:<10} {datos['unidades']:>4} {euros:>10.2f}")