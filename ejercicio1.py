def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoria")
    print("2. Busqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramienta")
    print("4. Agregar herramienta")
    print("5. Eliminar herramienta")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    try:
        opcion = int(input("Ingrese opción: "))
    except ValueError:
        opcion = 0
    if opcion < 1 or opcion > 6:
        print("Debe seleccionar una opción válida")
        opcion = 0
    return opcion


def buscar_codigo(diccionario, codigo):
    for clave in diccionario:
        if clave == codigo:
            return True
    return False


def unidades_categoria(herramientas, bodega, categoria):
    total = 0
    for codigo in herramientas:
        if herramientas[codigo][1].lower() == categoria.lower():
            if buscar_codigo(bodega, codigo):
                total += bodega[codigo][1]
    print("El total de unidades disponibles es:", total)


def busqueda_precio(herramientas, bodega, p_min, p_max):
    encontradas = []
    for codigo in bodega:
        precio = bodega[codigo][0]
        unidades = bodega[codigo][1]
        if p_min <= precio <= p_max and unidades != 0:
            encontradas.append(herramientas[codigo][0] + "--" + codigo)
    encontradas.sort()
    if len(encontradas) == 0:
        print("No hay herramientas en ese rango de precios.")
    else:
        print("Las herramientas encontradas son:", encontradas)


def actualizar_precio(bodega, codigo, nuevo_precio):
    if buscar_codigo(bodega, codigo):
        bodega[codigo][0] = nuevo_precio
        return True
    return False


def validar_codigo(codigo):
    return codigo.strip() != ""


def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_categoria(categoria):
    return categoria.strip() != ""


def validar_subcategoria(subcategoria):
    return subcategoria.strip() != ""


def validar_marca(marca):
    return marca.strip() != ""


def validar_pais_origen(pais_origen):
    return pais_origen.strip() != ""


def validar_es_electrica(es_electrica):
    return es_electrica.strip().lower() == "s" or es_electrica.strip().lower() == "n"


def validar_precio(precio):
    return precio > 0


def validar_unidades(unidades):
    return unidades >= 0


def agregar_herramienta(herramientas, bodega, codigo, nombre, categoria,
                        subcategoria, marca, pais_origen, es_electrica,
                        precio, unidades):
    if buscar_codigo(herramientas, codigo):
        return False
    herramientas[codigo] = [nombre, categoria, subcategoria, marca,
                            pais_origen, es_electrica]
    bodega[codigo] = [precio, unidades]
    return True

def eliminar_herramienta(herramientas, bodega, codigo):
    if buscar_codigo(herramientas, codigo):
        del herramientas[codigo]
        if buscar_codigo(bodega, codigo):
            del bodega[codigo]
        return True
    return False

herramientas = {
    'H001': ['Taladro Percutor', 'electrica', 'taladro', 'Bosch', 'Alemania', True],
    'H002': ['Martillo Carpintero', 'manual', 'martillo', 'Stanley', 'USA', False],
    'H003': ['Sierra Circular', 'electrica', 'sierra', 'DeWalt', 'USA', True],
    'H004': ['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza', True],
    'H005': ['Juego Llaves', 'manual', 'llave', 'Tramontina', 'Brasil', False],
    'H006': ['Lijadora Orbital', 'electrica', 'lijadora', 'Makita', 'Japon', True]
}

bodega = {
    'H001': [89990, 8],
    'H002': [12990, 15],
    'H003': [149990, 3],
    'H004': [199990, 0],
    'H005': [34990, 6],
    'H006': [79990, 4]
}

opcion = 0
while opcion != 6:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        categoria = input("Ingrese categoria a consultar: ")
        unidades_categoria(herramientas, bodega, categoria.strip())

    elif opcion == 2:
        rango_valido = False
        while not rango_valido:
            try:
                p_min = int(input("Ingrese precio minimo: "))
                p_max = int(input("Ingrese precio maximo: "))
                if p_min < 0 or p_max < 0 or p_min > p_max:
                    print("El precio minimo debe ser mayor o igual a cero y menor o igual al precio maximo")
                else:
                    rango_valido = True
            except ValueError:
                print("Debe ingresar valores enteros")
        busqueda_precio(herramientas, bodega, p_min, p_max)

    elif opcion == 3:
        otro = "s"
        while otro == "s":
            codigo = input("Ingrese codigo de la herramienta: ").strip().upper()
            try:
                nuevo_precio = int(input("Ingrese nuevo precio: "))
                if nuevo_precio > 0:
                    if actualizar_precio(bodega, codigo, nuevo_precio):
                        print("Precio actualizado")
                    else:
                        print("El codigo no existe")
                else:
                    print("El precio debe ser un entero mayor que cero")
            except ValueError:
                print("Debe ingresar valores enteros")

            otro = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
            while otro != "s" and otro != "n":
                print("Debe responder s o n")
                otro = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()

    elif opcion == 4:
        codigo = input("Ingrese codigo de la herramienta: ").strip().upper()
        nombre = input("Ingrese nombre: ").strip()
        categoria = input("Ingrese categoria: ").strip()
        subcategoria = input("Ingrese subcategoria: ").strip()
        marca = input("Ingrese marca: ").strip()
        pais_origen = input("Ingrese pais de origen: ").strip()
        es_electrica = input("¿Es electrica? (s/n): ").strip().lower()

        try:
            precio = int(input("Ingrese precio: "))
            unidades = int(input("Ingrese unidades: "))
            conversion_ok = True
        except ValueError:
            print("Debe ingresar valores enteros para precio y unidades")
            conversion_ok = False

        if conversion_ok:
            if not validar_codigo(codigo):
                print("El codigo no puede estar vacio")
            elif not validar_nombre(nombre):
                print("El nombre no puede estar vacio")
            elif not validar_categoria(categoria):
                print("La categoria no puede estar vacia")
            elif not validar_subcategoria(subcategoria):
                print("La subcategoria no puede estar vacia")
            elif not validar_marca(marca):
                print("La marca no puede estar vacia")
            elif not validar_pais_origen(pais_origen):
                print("El pais de origen no puede estar vacio")
            elif not validar_es_electrica(es_electrica):
                print("Debe ingresar 's' o 'n' en electrica")
            elif not validar_precio(precio):
                print("El precio debe ser un entero mayor que cero")
            elif not validar_unidades(unidades):
                print("Las unidades deben ser un entero mayor o igual a cero")
            else:
                es_electrica_bool = es_electrica == "s"
                if agregar_herramienta(herramientas, bodega, codigo, nombre,
                                       categoria, subcategoria, marca,
                                       pais_origen, es_electrica_bool,
                                       precio, unidades):
                    print("Herramienta agregada")
                else:
                    print("El codigo ya existe")

    elif opcion == 5:
        codigo = input("Ingrese codigo de la herramienta: ").strip().upper()
        if eliminar_herramienta(herramientas, bodega, codigo):
            print("Herramienta eliminada")
        else:
            print("El codigo no existe")

print("Programa finalizado")