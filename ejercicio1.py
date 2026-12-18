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


def validar_pais_origen(paisOrigen):
    return paisOrigen.strip() != ""


def validar_es_electrica(esElectrica):
    esElectrica = esElectrica.lower().strip()

    return esElectrica == "s" or esElectrica == "n"


def validar_precio(precio):
    return type(precio) == int and precio > 0


def validar_unidades(unidades):
    return type(unidades) == int and unidades >= 0

def leer_opcion():

    opcion = 0

    while opcion < 1 or opcion > 6:

        try:
            opcion = int(input("Ingrese opción: "))

            if opcion < 1 or opcion > 6:
                print("Debe seleccionar una opción válida")

        except ValueError:
            print("Debe seleccionar una opción válida")
            opcion = 0

    return opcion

def unidades_categoria(herramientas, bodega, categoria):

    totalUnidades = 0
    categoria = categoria.lower().strip()

    for codigo in herramientas:

        categoriaHerramienta = herramientas[codigo][1].lower()

        if categoriaHerramienta == categoria:

            totalUnidades = totalUnidades + bodega[codigo][1]

    print("El total de unidades disponibles es:", totalUnidades)


def busqueda_precio(herramientas, bodega, precioMinimo, precioMaximo):

    herramientasEncontradas = []

    for codigo in bodega:

        precio = bodega[codigo][0]
        unidades = bodega[codigo][1]

        if precio >= precioMinimo and precio <= precioMaximo and unidades != 0:

            nombre = herramientas[codigo][0]

            herramientasEncontradas.append(nombre + "--" + codigo)

    herramientasEncontradas.sort()

    if len(herramientasEncontradas) > 0:

        print("Las herramientas encontradas son:", herramientasEncontradas)

    else:

        print("No hay herramientas en ese rango de precios.")


def buscar_codigo(diccionario, codigo):

    if codigo in diccionario:
        return True

    else:
        return False


def actualizar_precio(bodega, codigo, nuevoPrecio):

    if buscar_codigo(bodega, codigo):

        bodega[codigo][0] = nuevoPrecio

        return True

    else:

        return False

def agregar_herramienta(herramientas, bodega, codigo, nombre,
                        categoria, subcategoria, marca, paisOrigen,
                        esElectrica, precio, unidades):

    if buscar_codigo(herramientas, codigo):

        return False

    else:

        herramientas[codigo] = [
            nombre,
            categoria,
            subcategoria,
            marca,
            paisOrigen,
            esElectrica
        ]

        bodega[codigo] = [precio, unidades]

        return True

def eliminar_herramienta(herramientas, bodega, codigo):

    if buscar_codigo(herramientas, codigo):

        del herramientas[codigo]
        del bodega[codigo]

        return True

    else:

        return False

def main():

    herramientas = {

        "H001": ["Taladro Percutor", "electrica",
                 "taladro", "Bosch", "Alemania", True],

        "H002": ["Martillo Carpintero", "manual",
                 "martillo", "Stanley", "USA", False],

        "H003": ["Sierra Circular", "electrica",
                 "sierra", "DeWalt", "USA", True],

        "H004": ["Nivel Laser", "medicion",
                 "nivel", "Leica", "Suiza", True],

        "H005": ["Juego Llaves", "manual",
                 "llave", "Tramontina", "Brasil", False],

        "H006": ["Lijadora Orbital", "electrica",
                 "lijadora", "Makita", "Japon", True]
    }

    bodega = {

        "H001": [89990, 8],
        "H002": [12990, 15],
        "H003": [149990, 3],
        "H004": [199990, 0],
        "H005": [34990, 6],
        "H006": [79990, 4]
    }

    opcion = 0

    while opcion != 6:

        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Unidades por categoría")
        print("2. Búsqueda de herramientas por rango de precio")
        print("3. Actualizar precio de herramienta")
        print("4. Agregar herramienta")
        print("5. Eliminar herramienta")
        print("6. Salir")
        print("====================================")

        opcion = leer_opcion()

        if opcion == 1:

            categoria = input("Ingrese categoría a consultar: ")

            if validar_categoria(categoria):

                unidades_categoria(
                    herramientas,
                    bodega,
                    categoria
                )

            else:

                print("La categoría no puede estar vacía")

        elif opcion == 2:

            datosValidos = False

            while datosValidos == False:

                try:

                    precioMinimo = int(input("Ingrese precio mínimo: "))

                    precioMaximo = int(input("Ingrese precio máximo: "))

                    if precioMinimo < 0 or precioMaximo < 0 or precioMinimo > precioMaximo:

                        print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")

                    else:

                        datosValidos = True

                except ValueError:

                    print("Debe ingresar valores enteros")

            busqueda_precio(
                herramientas,
                bodega,
                precioMinimo,
                precioMaximo
            )

        elif opcion == 3:

            continuar = "s"

            while continuar == "s":

                codigo = input(
                    "Ingrese código de la herramienta: "
                ).upper().strip()

                try:

                    nuevoPrecio = int(input("Ingrese nuevo precio: "))

                    if validar_precio(nuevoPrecio):

                        resultado = actualizar_precio(
                            bodega,
                            codigo,
                            nuevoPrecio
                        )

                        if resultado == True:

                            print("Precio actualizado")

                        else:

                            print("El código no existe")

                    else:

                        print("El nuevo precio debe ser un entero mayor que cero")

                except ValueError:

                    print("Debe ingresar un valor entero")

                continuar = input(
                    "¿Desea actualizar otro precio (s/n)?: "
                ).lower().strip()

                while continuar != "s" and continuar != "n":

                    print("Debe ingresar s o n")

                    continuar = input(
                        "¿Desea actualizar otro precio (s/n)?: "
                    ).lower().strip()

        elif opcion == 4:

            print("\n--- AGREGAR HERRAMIENTA ---")

            codigo = input("Ingrese código: ").upper().strip()

            nombre = input("Ingrese nombre: ")

            categoria = input("Ingrese categoría: ")

            subcategoria = input("Ingrese subcategoría: ")

            marca = input("Ingrese marca: ")

            paisOrigen = input("Ingrese país de origen: ")

            esElectrica = input(
                "¿Es eléctrica? (s/n): "
            ).lower().strip()

            precioTexto = input("Ingrese precio: ")

            unidadesTexto = input("Ingrese unidades: ")

            datosValidos = True

            if not validar_codigo(codigo):

                print("El código no puede estar vacío")
                datosValidos = False

            if not validar_nombre(nombre):

                print("El nombre no puede estar vacío")
                datosValidos = False

            if not validar_categoria(categoria):

                print("La categoría no puede estar vacía")
                datosValidos = False

            if not validar_subcategoria(subcategoria):

                print("La subcategoría no puede estar vacía")
                datosValidos = False

            if not validar_marca(marca):

                print("La marca no puede estar vacía")
                datosValidos = False

            if not validar_pais_origen(paisOrigen):

                print("El país de origen no puede estar vacío")
                datosValidos = False

            if not validar_es_electrica(esElectrica):

                print("Debe ingresar s o n")
                datosValidos = False

            try:

                precio = int(precioTexto)

                if not validar_precio(precio):

                    print("El precio debe ser mayor que cero")
                    datosValidos = False

            except ValueError:

                print("El precio debe ser un número entero")
                datosValidos = False
                precio = 0

            try:

                unidades = int(unidadesTexto)

                if not validar_unidades(unidades):

                    print("Las unidades deben ser mayor o igual a cero")
                    datosValidos = False

            except ValueError:

                print("Las unidades deben ser un número entero")
                datosValidos = False
                unidades = 0

            if datosValidos == True:

                esElectrica = esElectrica == "s"

                resultado = agregar_herramienta(
                    herramientas,
                    bodega,
                    codigo,
                    nombre.strip(),
                    categoria.strip(),
                    subcategoria.strip(),
                    marca.strip(),
                    paisOrigen.strip(),
                    esElectrica,
                    precio,
                    unidades
                )

                if resultado == True:

                    print("Herramienta agregada")

                else:

                    print("El código ya existe")

        elif opcion == 5:

            codigo = input(
                "Ingrese código de la herramienta: "
            ).upper().strip()

            resultado = eliminar_herramienta(
                herramientas,
                bodega,
                codigo
            )

            if resultado == True:

                print("Herramienta eliminada")

            else:

                print("El código no existe")

        elif opcion == 6:

            print("Programa finalizado.")




main()