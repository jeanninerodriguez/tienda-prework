import argparse
import csv
import logging
import sys
from collections import defaultdict


RUTA_PEDIDOS = "datos/pedidos.csv"


def leer_pedidos(ruta, errores):
    with open(ruta, encoding="utf-8") as f:
        for n, fila in enumerate(csv.DictReader(f), start=2):
            try:
                fila["cantidad"] = int(fila["cantidad"])
                fila["total_cents"] = int(fila["total_cents"])
            except ValueError:
                logging.error("Fila %d inválida: cantidad o total mal formado", n)
                errores.append(n)                 
                continue
            yield fila

def resumir(pedidos):
    resumen = defaultdict(lambda: {"unidades": 0, "total_cents": 0})
    for p in pedidos:
        clave = (p["fecha"][:7], p["categoria"])
        resumen[clave]["unidades"] += p["cantidad"]
        resumen[clave]["total_cents"] += p["total_cents"]
    return resumen
    
def main():
    parser = argparse.ArgumentParser(
        description="Genera un informe de ventas por mes y categoría."
    )

    grupo = parser.add_mutually_exclusive_group(required=True)
    grupo.add_argument("--mes", help="Mes a procesar en formato AAAA-MM")
    grupo.add_argument("--todos", action="store_true", help="Procesa todos los meses")
    
    parser.add_argument("--salida", help="Ruta del CSV de salida")
    parser.add_argument("--dry-run", action="store_true",
                        help="Muestra qué haría sin escribir nada")

    args = parser.parse_args()

    errores = []
    resumen = resumir(leer_pedidos(RUTA_PEDIDOS, errores))
    print(f"{'Mes':<8} {'Categoría':<10} {'Uds':>4} {'Total €':>10}")
    
    filas = []
    for (mes, categoria), datos in resumen.items():
        if args.mes and mes != args.mes:
            continue
        euros = datos["total_cents"] / 100
        print(f"{mes:<8} {categoria:<10} {datos['unidades']:>4} {euros:>10.2f}")
        filas.append([mes, categoria, datos["unidades"], datos["total_cents"]])
    if args.salida:
        if args.dry_run:
            print(f"[dry-run] Escribiría {len(filas)} filas en {args.salida}", file=sys.stderr)
        else:
            with open(args.salida, "w", newline="", encoding="utf-8") as f:
                escritor = csv.writer(f)
                escritor.writerow(["mes", "categoria", "unidades", "total_cents"])
                escritor.writerows(filas)
    if errores:
        return 1    
    return 0


if __name__ == "__main__":
    sys.exit(main())