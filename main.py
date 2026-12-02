"""
Sistema de Gestión de Inventario - Leather-Fashion (Consorcio de Cuero)
Proyecto Final - Taller Tecnológico I (Primer Semestre)

Aplicación de consola en Python que utiliza arreglos (listas), captura de datos
por teclado (input) y autenticación básica predefinida (hardcoded).
"""

# ==============================================================================
# DATOS PREDEFINIDOS (HARDCODED)
# ==============================================================================

# Arreglo de usuarios autorizados: [usuario, contraseña]
USUARIOS = [
    ["admin", "1234"],
    ["empleado", "cuero2026"],
]

# Arreglo con las sedes disponibles de la empresa
SEDES = [
    "Yumbo (Sede Principal)",
    "Cali (Sede Comercial 1)",
    "Cali (Sede Comercial 2)",
    "Medellín (Moda y Marroquinería)",
    "Medellín (Línea Equina y Talabartería)",
]

# Arreglo principal de inventario.
# Cada elemento es una lista con: [sede, nombre_prenda, cantidad, precio]
inventario = []


# ==============================================================================
# FUNCIONES DEL SISTEMA
# ==============================================================================


def iniciar_sesion():
    """Solicita usuario y contraseña y los valida contra el arreglo USUARIOS."""
    print("\n=== INICIO DE SESIÓN - LEATHER-FASHION ===")
    intentos = 3

    while intentos > 0:
        usuario = input("Usuario: ").strip()
        contrasena = input("Contraseña: ").strip()

        for cuenta in USUARIOS:
            if cuenta[0] == usuario and cuenta[1] == contrasena:
                print(f"\nBienvenido/a, {usuario}. Acceso autorizado.")
                return True

        intentos -= 1
        print(f"Credenciales incorrectas. Intentos restantes: {intentos}\n")

    print("Se agotaron los intentos. Cerrando el programa.")
    return False


def seleccionar_sede():
    """Muestra las sedes disponibles y devuelve el nombre de la sede elegida."""
    print("\n--- Seleccione una sede ---")
    for i in range(len(SEDES)):
        print(f"{i + 1}. {SEDES[i]}")

    while True:
        try:
            opcion = int(input("Número de sede: "))
            if 1 <= opcion <= len(SEDES):
                return SEDES[opcion - 1]
            print("Opción fuera de rango. Intente de nuevo.")
        except ValueError:
            print("Por favor, ingrese un número válido.")


def agregar_inventario():
    """Permite registrar una nueva prenda o producto en una sede."""
    print("\n=== AGREGAR PRODUCTO AL INVENTARIO ===")
    sede = seleccionar_sede()
    nombre = input("Nombre de la prenda o artículo: ").strip()

    if not nombre:
        print("El nombre no puede estar vacío.")
        return

    try:
        cantidad = int(input("Cantidad disponible: "))
        precio = float(input("Precio unitario (COP): "))
    except ValueError:
        print("Error: la cantidad y el precio deben ser números válidos.")
        return

    if cantidad < 0 or precio < 0:
        print("Error: la cantidad y el precio no pueden ser negativos.")
        return

    # Guardamos el producto como una lista dentro del arreglo inventario
    inventario.append([sede, nombre, cantidad, precio])
    print(f"Producto '{nombre}' agregado correctamente en {sede}.")


def menu_principal():
    """Ejecuta el ciclo principal del menú de opciones."""
    while True:
        print("\n==========================================")
        print("   SISTEMA DE INVENTARIO LEATHER-FASHION  ")
        print("==========================================")
        print("1. Agregar inventario")
        print("6. Salir")

        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            agregar_inventario()
        elif opcion == "6":
            print("Saliendo del sistema. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    if iniciar_sesion():
        menu_principal()
