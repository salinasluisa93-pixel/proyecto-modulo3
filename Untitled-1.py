"""
Sistema de Gestión de Compras de Clientes
==========================================
Aplicación de consola para registrar y administrar clientes y sus compras.

Estructuras utilizadas:
- list   -> clientes registrados, compras de cada cliente
- dict   -> información de cada cliente y de cada compra
- tuple  -> categorías de producto y métodos de pago (datos inmutables)
- set    -> control de correos únicos y categorías distintas compradas
"""

# ---------------------------------------------------------------------------
# DATOS INMUTABLES DEL SISTEMA (TUPLAS)
# ---------------------------------------------------------------------------
CATEGORIAS = ("Electrónica", "Ropa", "Alimentos", "Hogar", "Libros", "Deportes")
METODOS_PAGO = ("Efectivo", "Tarjeta de crédito", "Tarjeta de débito", "Transferencia")

# ---------------------------------------------------------------------------
# ESTRUCTURAS PRINCIPALES DE DATOS
# ---------------------------------------------------------------------------
# clientes: lista de diccionarios
#   {"id": int, "nombre": str, "email": str, "compras": [ {...}, ... ]}
clientes = []

# correos_registrados: set -> evita que dos clientes usen el mismo email
correos_registrados = set()

contador_id_cliente = 0
contador_id_compra = 0


# ---------------------------------------------------------------------------
# FUNCIONES DE VALIDACIÓN DE ENTRADA
# ---------------------------------------------------------------------------
def leer_entero(mensaje, minimo=None, maximo=None):
    """Solicita un entero por consola y lo valida dentro de un rango opcional."""
    while True:
        dato = input(mensaje).strip()
        if not dato.lstrip("-").isdigit():
            print("  ⚠ Debes ingresar un número entero válido.")
            continue
        valor = int(dato)
        if minimo is not None and valor < minimo:
            print(f"  ⚠ El valor debe ser mayor o igual a {minimo}.")
            continue
        if maximo is not None and valor > maximo:
            print(f"  ⚠ El valor debe ser menor o igual a {maximo}.")
            continue
        return valor


def leer_decimal(mensaje, minimo=0.01):
    """Solicita un número decimal (monto) y valida que sea positivo."""
    while True:
        dato = input(mensaje).strip().replace(",", ".")
        try:
            valor = float(dato)
        except ValueError:
            print("  ⚠ Ingresa un monto numérico válido (ej: 1500.50).")
            continue
        if valor < minimo:
            print(f"  ⚠ El monto debe ser mayor a {minimo}.")
            continue
        return valor


def leer_texto_no_vacio(mensaje):
    """Solicita un texto y valida que no esté vacío."""
    while True:
        dato = input(mensaje).strip()
        if dato == "":
            print("  ⚠ Este campo no puede quedar vacío.")
            continue
        return dato


def leer_email(mensaje):
    """Valida un formato de correo simple y que no esté duplicado."""
    while True:
        dato = input(mensaje).strip().lower()
        if "@" not in dato or "." not in dato.split("@")[-1] or dato.startswith("@"):
            print("  ⚠ Ingresa un correo con formato válido (ej: nombre@dominio.com).")
            continue
        if dato in correos_registrados:
            print("  ⚠ Ese correo ya está registrado con otro cliente.")
            continue
        return dato


def elegir_de_tupla(mensaje, opciones):
    """Muestra las opciones de una tupla y devuelve la elegida por índice."""
    for indice, opcion in enumerate(opciones, start=1):
        print(f"    {indice}. {opcion}")
    seleccion = leer_entero("  Selecciona una opción: ", 1, len(opciones))
    return opciones[seleccion - 1]


# ---------------------------------------------------------------------------
# FUNCIONES RECURSIVAS
# ---------------------------------------------------------------------------
def buscar_cliente_por_id_recursivo(lista_clientes, id_buscado, indice=0):
    """
    Búsqueda recursiva de un cliente por ID dentro de la lista de clientes.
    Devuelve el diccionario del cliente si lo encuentra, o None si no existe.
    """
    if indice >= len(lista_clientes):
        return None
    if lista_clientes[indice]["id"] == id_buscado:
        return lista_clientes[indice]
    return buscar_cliente_por_id_recursivo(lista_clientes, id_buscado, indice + 1)


def calcular_total_gastado_recursivo(lista_compras, indice=0):
    """
    Calcula recursivamente el monto total gastado sumando cada compra
    de la lista de compras de un cliente.
    """
    if indice >= len(lista_compras):
        return 0.0
    return lista_compras[indice]["monto"] + calcular_total_gastado_recursivo(
        lista_compras, indice + 1
    )


# ---------------------------------------------------------------------------
# FUNCIONES DE GESTIÓN DE CLIENTES
# ---------------------------------------------------------------------------
def generar_id_cliente():
    global contador_id_cliente
    contador_id_cliente += 1
    return contador_id_cliente


def generar_id_compra():
    global contador_id_compra
    contador_id_compra += 1
    return contador_id_compra


def registrar_cliente():
    print("\n--- Registrar nuevo cliente ---")
    nombre = leer_texto_no_vacio("  Nombre completo: ")
    email = leer_email("  Correo electrónico: ")

    nuevo_cliente = {
        "id": generar_id_cliente(),
        "nombre": nombre,
        "email": email,
        "compras": [],  # lista de diccionarios de compras
    }
    clientes.append(nuevo_cliente)
    correos_registrados.add(email)
    print(f"  ✔ Cliente registrado con éxito. ID asignado: {nuevo_cliente['id']}")


def listar_clientes():
    print("\n--- Listado de clientes ---")
    if not clientes:
        print("  No hay clientes registrados todavía.")
        return

    for cliente in clientes:
        cantidad_compras = len(cliente["compras"])
        print(
            f"  ID {cliente['id']:>3} | {cliente['nombre']:<25} | "
            f"{cliente['email']:<25} | Compras: {cantidad_compras}"
        )


def seleccionar_cliente_existente():
    """Solicita un ID y usa la búsqueda recursiva para retornar el cliente."""
    if not clientes:
        print("  No hay clientes registrados todavía.")
        return None

    id_cliente = leer_entero("  Ingresa el ID del cliente: ", 1)
    cliente = buscar_cliente_por_id_recursivo(clientes, id_cliente)
    if cliente is None:
        print("  ⚠ No se encontró un cliente con ese ID.")
    return cliente


# ---------------------------------------------------------------------------
# FUNCIONES DE GESTIÓN DE COMPRAS
# ---------------------------------------------------------------------------
def registrar_compra():
    print("\n--- Registrar nueva compra ---")
    listar_clientes()
    cliente = seleccionar_cliente_existente()
    if cliente is None:
        return

    producto = leer_texto_no_vacio("  Nombre del producto: ")

    print("  Categorías disponibles:")
    categoria = elegir_de_tupla("  Elige una categoría:", CATEGORIAS)

    monto = leer_decimal("  Monto de la compra: $")

    print("  Métodos de pago disponibles:")
    metodo_pago = elegir_de_tupla("  Elige un método de pago:", METODOS_PAGO)

    nueva_compra = {
        "id": generar_id_compra(),
        "producto": producto,
        "categoria": categoria,
        "monto": monto,
        "metodo_pago": metodo_pago,
    }
    cliente["compras"].append(nueva_compra)
    print(f"  ✔ Compra registrada con éxito para {cliente['nombre']}.")


def listar_compras_cliente():
    print("\n--- Compras de un cliente ---")
    listar_clientes()
    cliente = seleccionar_cliente_existente()
    if cliente is None:
        return

    compras = cliente["compras"]
    if not compras:
        print(f"  {cliente['nombre']} todavía no registra compras.")
        return

    print(f"\n  Compras de {cliente['nombre']}:")
    for compra in compras:
        print(
            f"    Compra #{compra['id']} | {compra['producto']:<20} | "
            f"{compra['categoria']:<12} | ${compra['monto']:.2f} | {compra['metodo_pago']}"
        )

    total = calcular_total_gastado_recursivo(compras)
    print(f"  Total gastado (cálculo recursivo): ${total:.2f}")


def buscar_cliente_menu():
    print("\n--- Buscar cliente por ID ---")
    if not clientes:
        print("  No hay clientes registrados todavía.")
        return

    id_cliente = leer_entero("  Ingresa el ID del cliente a buscar: ", 1)
    cliente = buscar_cliente_por_id_recursivo(clientes, id_cliente)

    if cliente is None:
        print("  ⚠ Cliente no encontrado.")
        return

    print(f"  ✔ Cliente encontrado: {cliente['nombre']} ({cliente['email']})")
    print(f"    Cantidad de compras registradas: {len(cliente['compras'])}")


def mostrar_categorias_y_metodos():
    print("\n--- Categorías disponibles ---")
    for categoria in CATEGORIAS:
        print(f"  - {categoria}")

    print("\n--- Métodos de pago disponibles ---")
    for metodo in METODOS_PAGO:
        print(f"  - {metodo}")


def generar_reporte_general():
    print("\n--- Reporte general de ventas ---")
    if not clientes:
        print("  No hay datos registrados todavía.")
        return

    total_general = 0.0
    categorias_vendidas = set()  # set -> categorías distintas que tuvieron ventas
    cantidad_compras_totales = 0

    for cliente in clientes:
        compras = cliente["compras"]
        for compra in compras:
            total_general += compra["monto"]
            categorias_vendidas.add(compra["categoria"])
            cantidad_compras_totales += 1

    print(f"  Clientes registrados     : {len(clientes)}")
    print(f"  Compras totales          : {cantidad_compras_totales}")
    print(f"  Monto total vendido      : ${total_general:.2f}")

    if categorias_vendidas:
        print(f"  Categorías con ventas    : {', '.join(sorted(categorias_vendidas))}")
    else:
        print("  Categorías con ventas    : ninguna todavía")

    # Cliente que más ha gastado (usando la función recursiva de suma)
    mejor_cliente = None
    mejor_monto = -1
    for cliente in clientes:
        gasto_cliente = calcular_total_gastado_recursivo(cliente["compras"])
        if gasto_cliente > mejor_monto:
            mejor_monto = gasto_cliente
            mejor_cliente = cliente

    if mejor_cliente and mejor_monto > 0:
        print(f"  Cliente con más compras  : {mejor_cliente['nombre']} (${mejor_monto:.2f})")


# ---------------------------------------------------------------------------
# MENÚ PRINCIPAL
# ---------------------------------------------------------------------------
def mostrar_menu():
    print("\n" + "=" * 50)
    print(" SISTEMA DE GESTIÓN DE COMPRAS DE CLIENTES")
    print("=" * 50)
    print("  1. Registrar cliente")
    print("  2. Registrar compra")
    print("  3. Listar clientes")
    print("  4. Ver compras de un cliente")
    print("  5. Buscar cliente por ID (recursivo)")
    print("  6. Ver categorías y métodos de pago")
    print("  7. Reporte general de ventas")
    print("  0. Salir")
    print("=" * 50)


def main():
    opciones_validas = range(0, 8)

    while True:
        mostrar_menu()
        opcion = leer_entero("Selecciona una opción: ", 0, 7)

        if opcion == 0:
            print("\nGracias por usar el sistema. ¡Hasta luego!")
            break
        elif opcion == 1:
            registrar_cliente()
        elif opcion == 2:
            registrar_compra()
        elif opcion == 3:
            listar_clientes()
        elif opcion == 4:
            listar_compras_cliente()
        elif opcion == 5:
            buscar_cliente_menu()
        elif opcion == 6:
            mostrar_categorias_y_metodos()
        elif opcion == 7:
            generar_reporte_general()
        else:
            # No debería alcanzarse porque leer_entero ya valida el rango
            continue


if __name__ == "__main__":
    main()