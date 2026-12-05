from inventario import (
    listar_productos,
    buscar_producto,
    filtrar_bajo_stock,
    calcular_valor_inventario,
    registrar_entrada,
)

productos = [
    {
        "codigo": "P001",
        "nombre": "Cuaderno",
        "categoria": "Papeleria",
        "precio": 45.0,
        "existencias": 12,
    },
    {
        "codigo": "P002",
        "nombre": "Lapiz",
        "categoria": "Papeleria",
        "precio": 8.0,
        "existencias": 0,
    },
    {
        "codigo": "P003",
        "nombre": "Carpeta",
        "categoria": "Papeleria",
        "precio": 32.5,
        "existencias": 5,
    },
]


def main():
    print("=== 1. LISTAR PRODUCTOS ===")
    listar_productos(productos)

    print("\n=== 2. BUSCAR PRODUCTO POR CÓDIGO ===")
    buscado = buscar_producto(productos, "P002")
    print("Resultado P002:", buscado)
    print("Resultado P999:", buscar_producto(productos, "P999"))

    print("\n=== 3. FILTRAR BAJO STOCK (limite=5) ===")
    bajo_stock = filtrar_bajo_stock(productos, limite=5)
    for prod in bajo_stock:
        print(f"- {prod['codigo']} | {prod['nombre']} | Existencias: {prod['existencias']}")

    print("\n=== 4. CALCULAR VALOR TOTAL DEL INVENTARIO ===")
    valor_total = calcular_valor_inventario(productos)
    print(f"Valor total del inventario: C$ {valor_total:.2f}")

    print("\n=== 5. REGISTRAR ENTRADA DE MERCANCÍA ===")
    exito_1 = registrar_entrada(productos, "P002", 20)
    print("Entrada de 20 unidades a P002 exitosa?:", exito_1)

    exito_2 = registrar_entrada(productos, "P002", -3)
    print("Entrada inválida (-3) a P002 exitosa?:", exito_2)

    exito_3 = registrar_entrada(productos, "P999", 10)
    print("Entrada a código inexistente (P999) exitosa?:", exito_3)

    print("\n=== INVENTARIO ACTUALIZADO ===")
    listar_productos(productos)
    print(f"Nuevo valor total del inventario: C$ {calcular_valor_inventario(productos):.2f}")


if __name__ == "__main__":
    main()