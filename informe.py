import csv

RUTA_PEDIDOS = "datos/pedidos.csv"


def leer_pedidos(ruta):
    with open(ruta, encoding="utf-8") as f:
        return list(csv.DictReader(f))


if __name__ == "__main__":
    for fila in leer_pedidos(RUTA_PEDIDOS):
        print(fila)