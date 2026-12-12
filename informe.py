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


if __name__ == "__main__":
    for fila in leer_pedidos(RUTA_PEDIDOS):
        print(fila)