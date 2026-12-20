from legacy.modelos import Producto

try:
    Producto("Camiseta básica", 0, 30, 350)
    print("Caso 1: creado")
except ValueError as error:
    print(f"400 Bad Request: {error}")

try:
    Producto("Camiseta básica", 500, 30, -1)
    print("Caso 2: creado")
except ValueError as error:
    print(f"400 Bad Request: {error}")

try:
    Producto("Camiseta básica", 500, 30)
    print("Caso 3: creado")
except ValueError as error:
    print(f"400 Bad Request: {error}")

try:
    Producto("Camiseta básica", 500, -3, 350)
    print("Caso 4: creado")
except ValueError as error:
    print(f"400 Bad Request: {error}")

try:
    Producto("Camiseta básica", 500, 30, 350)
    print("Caso 5: creado")
except ValueError as error:
    print(f"400 Bad Request: {error}")