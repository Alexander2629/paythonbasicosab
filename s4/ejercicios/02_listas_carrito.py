
# Crear el carrito de compras
carrito = [
    "Arroz",
    "Frijoles",
    "Aceite",
    "Azucar",
    "Cafe"
]

# 1. Agregar Leche al final
carrito.append("Leche")

# 2. Insertar Sal en la segunda posicion
carrito.insert(1, "Sal")

# 3. Eliminar Aceite
carrito.remove("Aceite")

# 4. Retirar el ultimo producto
carrito.pop()

# 5. Ordenar alfabeticamente
carrito.sort()

# 6. Mostrar todos los productos
print("Todos los productos:", carrito)

# 7. Mostrar los primeros tres productos
print("Primeros tres productos:", carrito[:3])

# 8. Mostrar los dos ultimos productos
print("Ultimos dos productos:", carrito[-2:])

# RETO EXTRA
carrito.extend(["Pan", "Huevos"])

# Ordenar nuevamente
carrito.sort()

print("Carrito final:", carrito)

