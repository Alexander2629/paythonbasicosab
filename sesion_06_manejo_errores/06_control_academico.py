"""
Sesión 06 - Manejo de errores
Tarea final: Sistema de registro de calificaciones con validaciones.

El programa guarda estudiantes (nombre, edad y calificación) en una lista
de diccionarios y permite registrarlos, mostrarlos, sacar el promedio
general y buscarlos por nombre. Usa try / except para que el programa
no se cierre cuando el usuario escribe algo que no es un número.
"""

NOTA_MINIMA = 0
NOTA_MAXIMA = 100


def mostrar_menu():
    """Muestra las opciones del menú principal."""
    print("\n========= CONTROL ACADÉMICO =========")
    print("1. Registrar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Consultar promedio general")
    print("4. Buscar estudiante")
    print("5. Salir")
    print("=====================================")


def buscar_por_nombre(estudiantes, nombre):
    """Devuelve el diccionario del estudiante con ese nombre o None si no existe.

    La comparación no distingue mayúsculas de minúsculas.
    """
    for estudiante in estudiantes:
        if estudiante.get("nombre", "").lower() == nombre.lower():
            return estudiante
    return None


def pedir_nombre(estudiantes):
    """Pide el nombre hasta que no esté vacío ni repetido y lo devuelve."""
    while True:
        nombre = input("Nombre del estudiante: ").strip()
        if nombre == "":
            print("Error: el nombre no puede estar vacío.")
        elif buscar_por_nombre(estudiantes, nombre) is not None:
            print(f"Error: el estudiante '{nombre}' ya está registrado.")
        else:
            return nombre


def pedir_edad():
    """Pide la edad hasta que sea un número entero mayor que 0 y la devuelve."""
    while True:
        try:
            edad = int(input("Edad: "))
        except ValueError:
            print("Error: la edad debe ser un número entero (ejemplo: 20).")
            continue
        if edad <= 0:
            print("Error: la edad debe ser mayor que 0.")
        else:
            return edad


def pedir_calificacion():
    """Pide la calificación hasta que sea un número entre 0 y 100 y la devuelve."""
    while True:
        try:
            nota = float(input(f"Calificación ({NOTA_MINIMA}-{NOTA_MAXIMA}): "))
        except ValueError:
            print("Error: la calificación debe ser un número (ejemplo: 90).")
            continue
        if nota < NOTA_MINIMA:
            print("Error: la calificación no puede ser negativa.")
        elif nota > NOTA_MAXIMA:
            print(f"Error: la calificación no puede ser mayor que {NOTA_MAXIMA}.")
        else:
            return nota


def registrar_estudiante(estudiantes):
    """Pide los datos de un estudiante, los valida y lo agrega a la lista."""
    print("\n--- Registrar estudiante ---")
    nombre = pedir_nombre(estudiantes)
    edad = pedir_edad()
    calificacion = pedir_calificacion()
    estudiante = {"nombre": nombre, "edad": edad, "calificacion": calificacion}
    estudiantes.append(estudiante)
    print(f"Estudiante '{nombre}' registrado correctamente.")


def mostrar_estudiantes(estudiantes):
    """Muestra todos los estudiantes registrados con un ciclo for."""
    print("\n--- Lista de estudiantes ---")
    if len(estudiantes) == 0:
        print("No hay estudiantes registrados todavía.")
        return
    for numero, estudiante in enumerate(estudiantes, start=1):
        print(f"{numero}. {estudiante.get('nombre')} | "
              f"Edad: {estudiante.get('edad')} | "
              f"Calificación: {estudiante.get('calificacion')}")


def calcular_promedio(estudiantes):
    """Devuelve el promedio de calificaciones o None si la lista está vacía."""
    if len(estudiantes) == 0:
        return None
    suma = 0
    for estudiante in estudiantes:
        suma += estudiante.get("calificacion", 0)
    return suma / len(estudiantes)


def consultar_promedio(estudiantes):
    """Muestra el promedio general de calificaciones."""
    print("\n--- Promedio general ---")
    promedio = calcular_promedio(estudiantes)
    if promedio is None:
        print("No se puede calcular el promedio: no hay estudiantes registrados.")
    else:
        print(f"El promedio general es: {promedio:.2f} ({len(estudiantes)} estudiante(s))")


def buscar_estudiante(estudiantes):
    """Pide un nombre y muestra los datos del estudiante si existe."""
    print("\n--- Buscar estudiante ---")
    nombre = input("Nombre a buscar: ").strip()
    if nombre == "":
        print("Error: escriba un nombre para buscar.")
        return
    estudiante = buscar_por_nombre(estudiantes, nombre)
    if estudiante is None:
        print(f"El estudiante '{nombre}' no existe en el registro.")
    else:
        print("Estudiante encontrado:")
        print(f"  Nombre: {estudiante.get('nombre')}")
        print(f"  Edad: {estudiante.get('edad')}")
        print(f"  Calificación: {estudiante.get('calificacion')}")


def main():
    """Ciclo principal del programa con el menú de opciones."""
    estudiantes = []
    while True:
        mostrar_menu()
        opcion = input("Elija una opción (1-5): ").strip()
        if opcion == "1":
            registrar_estudiante(estudiantes)
        elif opcion == "2":
            mostrar_estudiantes(estudiantes)
        elif opcion == "3":
            consultar_promedio(estudiantes)
        elif opcion == "4":
            buscar_estudiante(estudiantes)
        elif opcion == "5":
            print("Gracias por usar el sistema. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Escriba un número del 1 al 5.")


if __name__ == "__main__":
    main()
