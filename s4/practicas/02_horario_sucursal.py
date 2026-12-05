# 1. Crear una tupla con los días de atención (lunes a viernes)
dias_atencion = ("Lunes", "Martes", "Miércoles", "Jueves", "Viernes")

# 2. Crear otra tupla con la hora de apertura y cierre
horario = ("8:00 AM", "5:00 PM")

# 3. Mostrar el primer y último día de atención
print("3. Primer día de atención:", dias_atencion[0])
print("   Último día de atención:", dias_atencion[-1])

# 4. Mostrar el horario de apertura y cierre utilizando desempaquetado
apertura, cierre = horario
print(f"4. Horario de atención: Apertura {apertura} - Cierre {cierre}")

# 5. Comprobar si "Sabado" está incluido entre los días de atención
hay_sabado = "Sabado" in dias_atencion
print("5. ¿Atiende el sábado ('Sabado')?:", hay_sabado)

# 6. Recorrer los días y mostrarlos individualmente
print("6. Días de atención:")
for dia in dias_atencion:
    print(f"   - {dia}")

# Reto extra: mostrar cuántos días atiende la sucursal utilizando len()
print(f"\nReto extra: La sucursal atiende {len(dias_atencion)} días a la semana.")