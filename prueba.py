import datetime


menu = [
    {"id": 1, "nombre": "Pizza Margarita", "descripcion": "Queso, tomate, albahaca", "tamaños": ["S", "M", "L"], "precios": [10000, 15000, 20000]},
    {"id": 2, "nombre": "Hamburguesa Clásica", "descripcion": "Carne, queso, lechuga, tomate", "tamaños": ["S", "M", "L"], "precios": [8000, 12000, 16000]},
    {"id": 3, "nombre": "Ensalada César", "descripcion": "Lechuga, pollo, aderezo César", "tamaños": ["Única"], "precios": [9000]},
]

clientes = []
ordenes = []
cliente_activo = None


def registrar_cliente():
    global cliente_activo
    nombre = input("Nombre: ")
    mail = input("Email: ")
    telefono = input("Teléfono: ")
    nuevo_cliente = {
        "id": len(clientes) + 1,
        "nombre": nombre,
        "mail": mail,
        "telefono": telefono
    }
    clientes.append(nuevo_cliente)
    cliente_activo = nuevo_cliente
    print("✅ Cliente registrado con éxito!\n")


def mostrar_menu():
    print("\n--- MENÚ DEL RESTAURANTE ---")
    for plato in menu:
        print(f"\n{plato['id']}. {plato['nombre']} - {plato['descripcion']}")
        for i, t in enumerate(plato["tamaños"]):
            print(f"   {i+1}. Tamaño {t} - ${plato['precios'][i]}")
    print("-----------------------------\n")


def hacer_orden():
    global cliente_activo
    if not cliente_activo:
        print("⚠️ Debes registrarte primero.\n")
        return

    mostrar_menu()
    id_plato = int(input("Elige el número de plato: "))
    plato = next((p for p in menu if p["id"] == id_plato), None)
    if not plato:
        print("Plato no válido.")
        return

    for i, t in enumerate(plato["tamaños"]):
        print(f"{i+1}. {t} - ${plato['precios'][i]}")

    tamaño = int(input("Elige el tamaño: ")) - 1
    cantidad = int(input("Cantidad: "))

    print("Medio de pago:\n1. Tarjeta Débito\n2. Tarjeta Crédito\n3. Efectivo\n4. Bono")
    pago_opcion = int(input("Elige: "))
    formas_pago = ["Tarjeta Débito", "Tarjeta Crédito", "Efectivo", "Bono"]
    forma_pago = formas_pago[pago_opcion - 1]

    precio_unit = plato["precios"][tamaño]
    total = precio_unit * cantidad
    orden = {
        "numero": len(ordenes) + 1,
        "fecha": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "cliente": cliente_activo,
        "plato": plato["nombre"],
        "cantidad": cantidad,
        "total": total,
        "forma_pago": forma_pago
    }
    ordenes.append(orden)

    print("\n✅ Orden registrada con éxito!\n")
    imprimir_orden(orden)


def imprimir_orden(orden):
    print("\n----- ORDEN -----")
    print(f"Número: {orden['numero']}")
    print(f"Fecha: {orden['fecha']}")
    print(f"Cliente: {orden['cliente']['nombre']}")
    print(f"Plato: {orden['plato']}")
    print(f"Cantidad: {orden['cantidad']}")
    print(f"Total: ${orden['total']}")
    print(f"Pago: {orden['forma_pago']}")
    print("-----------------\n")


def ver_mis_datos():
    global cliente_activo
    if not cliente_activo:
        print("⚠️ No estás registrado.\n")
        return
    print("\n--- MIS DATOS ---")
    for k, v in cliente_activo.items():
        print(f"{k}: {v}")
    print("-----------------\n")


def ver_mis_ordenes():
    global cliente_activo
    if not cliente_activo:
        print("⚠️ No estás registrado.\n")
        return
    print("\n--- MIS ÓRDENES ---")
    for o in ordenes:
        if o["cliente"]["id"] == cliente_activo["id"]:
            imprimir_orden(o)
    print("-------------------\n")


def main():
    while True:
        print("====== APP RESTAURANTE ======")
        print("1. Registrar cliente")
        print("2. Consultar menú")
        print("3. Hacer orden")
        print("4. Ver mis datos")
        print("5. Ver mis órdenes")
        print("6. Salir")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            registrar_clien…