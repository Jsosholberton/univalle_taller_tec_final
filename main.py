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

# Arreglo principal de inventario con semilla de datos inicial.
# Cada elemento es una lista con: [sede, nombre_prenda, cantidad, precio]
inventario = [
    ["Yumbo (Sede Principal)", "Chaqueta de cuero clásica", 18, 380000.0],
    ["Yumbo (Sede Principal)", "Botas de cuero artesanal", 12, 260000.0],
    ["Cali (Sede Comercial 1)", "Pantalón en cuero fino", 10, 310000.0],
    ["Cali (Sede Comercial 1)", "Billetera de cuero premium", 25, 85000.0],
    ["Cali (Sede Comercial 2)", "Cinturón trenzado en cuero", 20, 75000.0],
    ["Cali (Sede Comercial 2)", "Bolso manos libres de cuero", 8, 220000.0],
    ["Medellín (Moda y Marroquinería)", "Chaqueta biker en cuero", 14, 420000.0],
    ["Medellín (Moda y Marroquinería)", "Morral ejecutivo de cuero", 9, 340000.0],
    ["Medellín (Línea Equina y Talabartería)", "Montura para caballo ergonómica", 5, 1350000.0],
    ["Medellín (Línea Equina y Talabartería)", "Riendas y cabezada en cuero tratado", 11, 195000.0],
    ["Medellín (Línea Equina y Talabartería)", "Aperos completos de exhibición", 4, 480000.0],
]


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


def consultar_inventario():
    """Muestra todas las prendas registradas en el inventario."""
    print("\n=== INVENTARIO ACTUAL ===")
    if len(inventario) == 0:
        print("El inventario está vacío.")
        return

    for i in range(len(inventario)):
        producto = inventario[i]
        print(
            f"{i + 1}. [{producto[0]}] {producto[1]} | "
            f"Cantidad: {producto[2]} | Precio: ${producto[3]:,.0f}"
        )


def editar_inventario():
    """Permite modificar el nombre, la cantidad o el precio de un producto."""
    print("\n=== EDITAR INVENTARIO ===")
    if len(inventario) == 0:
        print("No hay productos para editar.")
        return

    consultar_inventario()

    try:
        indice = int(input("\nIngrese el número del producto a editar: ")) - 1
    except ValueError:
        print("Por favor, ingrese un número válido.")
        return

    if indice < 0 or indice >= len(inventario):
        print("Número de producto no válido.")
        return

    producto = inventario[indice]
    print(f"\nEditando: {producto[1]} ({producto[0]})")

    nuevo_nombre = input(f"Nuevo nombre (Enter para dejar '{producto[1]}'): ").strip()
    if nuevo_nombre:
        producto[1] = nuevo_nombre

    nueva_cantidad = input(f"Nueva cantidad (Enter para dejar {producto[2]}): ").strip()
    if nueva_cantidad:
        try:
            cant = int(nueva_cantidad)
            if cant >= 0:
                producto[2] = cant
            else:
                print("La cantidad no puede ser negativa. Se mantiene la anterior.")
        except ValueError:
            print("Valor inválido. Se mantiene la cantidad anterior.")

    nuevo_precio = input(f"Nuevo precio (Enter para dejar {producto[3]}): ").strip()
    if nuevo_precio:
        try:
            prec = float(nuevo_precio)
            if prec >= 0:
                producto[3] = prec
            else:
                print("El precio no puede ser negativo. Se mantiene el anterior.")
        except ValueError:
            print("Valor inválido. Se mantiene el precio anterior.")

    print("Producto actualizado correctamente.")


def registrar_venta():
    """Registra la salida o venta de un producto descontando su cantidad."""
    print("\n=== REGISTRAR VENTA / SALIDA ===")
    if len(inventario) == 0:
        print("No hay productos en el inventario.")
        return

    consultar_inventario()

    try:
        indice = int(input("\nNúmero del producto vendido: ")) - 1
        cantidad_venta = int(input("Cantidad vendida: "))
    except ValueError:
        print("Error: ingrese números válidos.")
        return

    if indice < 0 or indice >= len(inventario):
        print("Número de producto no válido.")
        return

    if cantidad_venta <= 0:
        print("La cantidad a vender debe ser mayor que cero.")
        return

    producto = inventario[indice]
    if cantidad_venta > producto[2]:
        print(f"Stock insuficiente. Solo hay {producto[2]} unidades disponibles.")
        return

    producto[2] -= cantidad_venta
    total = cantidad_venta * producto[3]
    print(
        f"Venta registrada: {cantidad_venta} x {producto[1]}. "
        f"Total: ${total:,.0f}. Stock restante: {producto[2]}."
    )


def vista_cliente():
    """Muestra el catálogo por sede indicando disponibilidad, cantidad y precio."""
    print("\n=== OPCIÓN CLIENTE - CATÁLOGO POR SEDE ===")
    if len(inventario) == 0:
        print("Aún no hay prendas registradas en el sistema.")
        return

    sede = seleccionar_sede()
    print(f"\nProductos en {sede}:")
    encontrados = False

    for producto in inventario:
        if producto[0] == sede:
            encontrados = True
            estado = "Disponible" if producto[2] > 0 else "Agotado"
            print(
                f"- {producto[1]} | Estado: {estado} | "
                f"Cantidad: {producto[2]} | Precio: ${producto[3]:,.0f}"
            )

    if not encontrados:
        print("No hay prendas registradas en esta sede.")


# ==============================================================================
# MENÚ PRINCIPAL
# ==============================================================================


def menu_principal():
    """Ejecuta el ciclo principal del menú de opciones."""
    while True:
        print("\n==========================================")
        print("   SISTEMA DE INVENTARIO LEATHER-FASHION  ")
        print("==========================================")
        print("1. Agregar inventario")
        print("2. Consultar inventario")
        print("3. Editar inventario")
        print("4. Registrar venta / salida")
        print("5. Opción Cliente (ver prendas por sede)")
        print("6. Salir")

        opcion = input("Seleccione una opción (1-6): ").strip()

        if opcion == "1":
            agregar_inventario()
        elif opcion == "2":
            consultar_inventario()
        elif opcion == "3":
            editar_inventario()
        elif opcion == "4":
            registrar_venta()
        elif opcion == "5":
            vista_cliente()
        elif opcion == "6":
            print("Saliendo del sistema. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    if iniciar_sesion():
        menu_principal()
