#sesion_05_funciones/
#└── gestor_inventario/
#    ├── inventario.py
#    └── main.py
def listar_productos(productos):
    """Recibe una lista de productos y muestra sus datos."""
    if not productos:
        print("No hay productos registrados en el inventario.")
        return

    print("--------------------")
    for producto in productos:
        print(f"Código:      {producto['codigo']}")
        print(f"Nombre:      {producto['nombre']}")
        print(f"Categoría:   {producto['categoria']}")
        print(f"Precio:      C$ {producto['precio']:.2f}")
        print(f"Existencias: {producto['existencias']}")
        print("--------------------")


def buscar_producto(productos, codigo):
    """Busca un producto por su código y devuelve el diccionario encontrado o None."""
    codigo_buscado = codigo.strip().upper()
    for producto in productos:
        if producto["codigo"].strip().upper() == codigo_buscado:
            return producto
    return None


def filtrar_bajo_stock(productos, limite=5):
    """Devuelve una nueva lista con productos cuyas existencias sean <= al límite."""
    return [
        producto for producto in productos
        if producto["existencias"] <= limite
    ]


def calcular_valor_inventario(productos):
    """Calcula y devuelve el valor monetario total del inventario."""
    total = 0.0
    for producto in productos:
        total += producto["precio"] * producto["existencias"]
    return total


def registrar_entrada(productos, codigo, cantidad):
    """
    Busca un producto por código y suma 'cantidad' a sus existencias.
    Devuelve True si tiene éxito, o False si los datos no son válidos o no existe.
    """
    if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
        return False

    producto = buscar_producto(productos, codigo)
    if producto is None:
        return False

    producto["existencias"] += cantidad
    return True