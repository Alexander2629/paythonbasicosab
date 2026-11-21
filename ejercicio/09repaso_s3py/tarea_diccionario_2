# Diccionario base con los campos de la ficha del cliente (incluyendo edad)
cliente = {
    "codigo": "",
    "nombre": "",
    "edad": 0,
    "telefono": "",
    "ciudad": "",
    "estado": "Pendiente"  # Valor inicial por defecto[cite: 7]
}

# Ciclo para solicitar y validar todos los datos obligatorios
while True:
    cliente["codigo"] = input("Ingrese el código del cliente: ").strip()
    cliente["nombre"] = input("Ingrese el nombre del cliente: ").strip()
    edad_texto = input("Ingrese la edad del cliente: ").strip()
    cliente["telefono"] = input("Ingrese el teléfono del cliente: ").strip()
    cliente["ciudad"] = input("Ingrese la ciudad del cliente: ").strip()

    # Validar que los textos no estén vacíos y que la edad sea un número mayor a 0
    if not (cliente["codigo"] and cliente["nombre"] and cliente["telefono"] and cliente["ciudad"]):
        print("⚠️ Todos los campos de texto son obligatorios. Inténtalo de nuevo.\n")
        continue

    try:
        edad_num = int(edad_texto)
        if edad_num <= 0:
            print("⚠️ La edad debe ser mayor a cero. Inténtalo de nuevo.\n")
            continue
        cliente["edad"] = edad_num
        break
    except ValueError:
        print("⚠️ Ingrese una edad válida (número entero). Inténtalo de nuevo.\n")

# 1. Mostrar el nombre del cliente[cite: 7]
print("\n1. Nombre del cliente:", cliente["nombre"])
print("   Edad registrada:", cliente["edad"])

# 2. Consultar el correo electrónico utilizando get(). Si no existe, mostrar "No registrado"[cite: 7]
print("2. Correo electrónico:", cliente.get("correo", "No registrado"))

# 3. Actualizar el teléfono[cite: 7]
nuevo_telefono = input("\n3. Ingrese el nuevo teléfono para actualizar: ").strip()
if nuevo_telefono:
    cliente["telefono"] = nuevo_telefono

# 4. Cambiar la ciudad a León[cite: 7]
cliente["ciudad"] = "León"
print("4. Ciudad actualizada a:", cliente["ciudad"])

# 5. Cambiar el estado a "Activo"[cite: 7]
cliente["estado"] = "Activo"
print("5. Estado actualizado a:", cliente["estado"])

# 6. Agregar el correo electrónico[cite: 7]
correo_nuevo = input("6. Ingrese el correo electrónico a registrar: ").strip()
if correo_nuevo:
    cliente["correo"] = correo_nuevo

# Reto extra: agregar 50 puntos utilizando get() para evitar errores si no existen[cite: 7]
cliente["puntos"] = cliente.get("puntos", 0) + 50

# 7. Mostrar todo el registro utilizando items()[cite: 7]
print("\n7. Registro completo del cliente:")
for clave, valor in cliente.items():
    print(f"   {clave}: {valor}")