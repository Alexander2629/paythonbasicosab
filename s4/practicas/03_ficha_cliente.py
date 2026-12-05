cliente = {
    "codigo": "C001",
    "nombre": "Carlos Ruiz",
    "telefono": "88887777",
    "ciudad": "Managua",
    "estado": "Pendiente",
}

# 1. Mostrar el nombre del cliente
print("Nombre:", cliente["nombre"])

# 2. Consultar correo con get()
print("Correo:", cliente.get("correo", "No registrado"))

# 3, 4, 5 y 6. Actualizar datos y agregar correo
cliente["telefono"] = "89990000"
cliente["ciudad"] = "León"
cliente["estado"] = "Activo"
cliente["correo"] = "carlos.ruiz@ejemplo.com"

# Reto extra: agregar 50 puntos de forma segura con get()
cliente["puntos"] = cliente.get("puntos", 0) + 50

# 7. Mostrar todo el registro con items()
print("\nFicha actualizada:")
for clave, valor in cliente.items():
    print(f"- {clave}: {valor}")
    