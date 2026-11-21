# Diccionario inicial del cliente
cliente = {
    "codigo": "C001",
    "nombre": "Carlos Ruiz",
    "telefono": "88887777",
    "ciudad": "Managua",
    "estado": "Pendiente"
}

# 1. Mostrar el nombre del cliente
print("1. Nombre del cliente:", cliente["nombre"])

# 2. Consultar el correo electrónico utilizando get(). Si no existe, mostrar "No registrado"
correo = cliente.get("correo", "No registrado")
print("2. Correo electrónico:", correo)

# 3. Actualizar el teléfono
cliente["telefono"] = "87654321"

# 4. Cambiar la ciudad a León
cliente["ciudad"] = "León"

# 5. Cambiar el estado a "Activo"
cliente["estado"] = "Activo"

# 6. Agregar el correo electrónico
cliente["correo"] = "carlos.ruiz@empresa.com"

# Reto extra: agregar 50 puntos al cliente utilizando get() para evitar errores
# si todavía no tiene puntos registrados
cliente["puntos"] = cliente.get("puntos", 0) + 50

# 7. Mostrar todo el registro utilizando items()
print("\n7. Registro completo del cliente:")
for clave, valor in cliente.items():
    print(f"   {clave}: {valor}")