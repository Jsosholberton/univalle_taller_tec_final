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


if __name__ == "__main__":
    iniciar_sesion()
