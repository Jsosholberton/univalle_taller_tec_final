# Sistema de Gestión de Inventario – Leather-Fashion (Consorcio de Cuero)

Proyecto final de la asignatura **Taller Tecnológico I (GR53C)** – Tecnología en Desarrollo de Software, Facultad de Ingeniería, **Universidad del Valle (Sede Yumbo)**.

## Integrantes

- **Sebastian Caipe Ceballos** – 2669924
- **Johnatan Steven Ortiz Salazar** – 2670004

**Docente:** Alexis Moreno Martínez

---

## Descripción

Aplicación de consola desarrollada en **Python** para centralizar la gestión del inventario de la empresa **Leather-Fashion** en sus cinco sedes de Colombia:

1. Yumbo (Sede Principal)
2. Cali (Sede Comercial 1)
3. Cali (Sede Comercial 2)
4. Medellín (Moda y Marroquinería)
5. Medellín (Línea Equina y Talabartería)

El sistema está diseñado a nivel de primer semestre utilizando arreglos (listas), captura de datos por teclado (`input()`), validaciones básicas y autenticación predefinida (*hardcoded*).

## Funcionalidades

1. **Inicio de sesión (Usuarios):** Validación de usuario y contraseña (máximo 3 intentos) para restringir el acceso a personal autorizado.
2. **Agregar inventario:** Registro de nuevas prendas o artículos indicando sede, nombre, cantidad y precio unitario (COP).
3. **Consultar inventario:** Visualización del listado completo de productos con su sede, stock y precio.
4. **Editar inventario:** Actualización de nombre, cantidad o precio de cualquier producto existente.
5. **Registrar venta / salida:** Descuento automático del inventario con validación de existencias y cálculo del total de la venta.
6. **Opción Cliente:** Consulta del catálogo filtrado por sede, indicando estado (*Disponible* o *Agotado*), cantidad y precio.
7. **Semilla de datos inicial:** Precarga de 11 productos distribuidos en las 5 sedes para pruebas inmediatas.

## Requisitos y Ejecución

- Python 3.8 o superior (no requiere librerías externas).

```bash
git clone https://github.com/Jsosholberton/univalle_taller_tec_final.git
cd univalle_taller_tec_final
python main.py
```

## Credenciales de Prueba

| Usuario | Contraseña |
| :--- | :--- |
| `admin` | `1234` |
| `empleado` | `cuero2026` |
