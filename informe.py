import csv
import logging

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
    resumen = {}
    for p in pedidos:
        clave = (p["fecha"][:7], p["categoria"])
        if clave not in resumen:
            resumen[clave] = {"unidades": 0, "total_cents": 0}
        resumen[clave]["unidades"] += p["cantidad"]
        resumen[clave]["total_cents"] += p["total_cents"]
    return resumen

if __name__ == "__main__":
    resumen = resumir(leer_pedidos(RUTA_PEDIDOS))
    for clave, datos in resumen.items():
        print(clave, datos)