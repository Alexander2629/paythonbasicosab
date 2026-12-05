# Lista inicial del carrito
carrito = ["Arroz", "Frijoles", "Aceite", "Azucar", "Cafe"]

# 1. Agregar "Leche" al final del carrito
carrito.append("Leche")

# 2. Insertar "Sal" en la segunda posición (índice 1)
carrito.insert(1, "Sal")

# 3. Eliminar "Aceite" del carrito
carrito.remove("Aceite")

# 4. Utilizar pop() para retirar el último producto agregado
ultimo_retirado = carrito.pop()
print("4. Producto retirado con pop():", ultimo_retirado)

# 5. Ordenar los productos alfabéticamente
carrito.sort()

# 6. Mostrar todos los productos
print("6. Todos los productos en el carrito:", carrito)

# 7. Mostrar los primeros tres productos
print("7. Primeros tres productos:", carrito[:3])

# 8. Mostrar los dos últimos productos
print("8. Dos últimos productos:", carrito[-2:])

# Reto extra: agregar "Pan" y "Huevos" utilizando extend() y mostrar nuevamente ordenado
carrito.extend(["Pan", "Huevos"])
carrito.sort()
print("\nReto extra - Carrito actualizado y ordenado:", carrito)