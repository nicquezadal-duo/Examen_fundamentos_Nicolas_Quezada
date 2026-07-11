
arreglos = {}
bodega = {}

def validar_codigo(codigo):
    if codigo.strip() == "":
        return False
    if codigo.upper() in arreglos:
        return False
    return True

def validar_texto(texto):
    return texto.strip() != ""

def validar_tamaño(tamaño):
    return tamaño.upper() in ["S", "M", "L"]

def validar_incluye_tarjeta(tarjeta):
    return tarjeta.lower() in ["s", "n"]

def validar_precio(precio):
    if type(precio) != int:
        return False
    return precio > 0

def validar_unidades(unidades):
    if type(unidades) != int:
        return False
    return unidades > 0

def unidades_tipo(tipo):
    total = 0
    for tipos in arreglos:
        if arreglos[tipos][1].lower() == tipo.lower():
            total += bodega[tipos][1]
        print("unidades total: ", total)

def busqueda_precio(p_min, p_max):
    lista = []

    for tipos in bodega:
        precio = bodega[tipos][0]
        unidades = bodega[tipos][1]
        if precio >= p_min and precio <= p_max and unidades > 0:
            lista.append(arreglos[tipos][0] + "--" + tipos)
    if len(lista) == 0:
        print("No hay arreglos en ese rango de precios.")
    else:
        lista.sort()
        for juego in lista:
            print(juego)

def actualizar_precio(codigo, nuevo_precio):
    codigo = codigo.upper()
    if codigo in bodega:
        bodega[codigo][0] = nuevo_precio
        return True
    return False

def agregar_arreglo(codigo, nombre, tipo, color_principal, incluye_tarjeta, tamaño, unidades, precio, temporada):
    codigo = codigo.upper()
    if codigo in arreglos:
        return False
    
    arreglos[codigo] = [
        codigo,
        nombre,
        tipo,
        color_principal,
        tamaño,
        incluye_tarjeta,
        temporada,
        unidades,
        precio,
    ]
    bodega[codigo] = [precio, unidades]
    return True

def eliminar_arreglo(codigo):
    codigo = codigo.upper()
    if codigo in arreglos:
        del arreglos[codigo]
        del bodega[codigo]
        return True
    return False

opcion = 0
while opcion != 6:
    print("="*12, "MENU PRINCIPAL", "="*12)
    print("1. unidades por tipo de arreglo")
    print("2. Busqueda de arreglos por rango de precio")
    print("3. Actualizar precio de arreglo")
    print("4. Agregar arreglo")
    print("5. Eliminar arrgelo")
    print("6. Salir")
    print("="*40)

    try:
        opcion = int(input("seleccione una opcion: "))
    except:
        print("debe seleccionar una opcion valida: ")
        continue
    
    if opcion == 1:
        tipo = input("ingrese tipo de arreglo a consultar: ")
        unidades_tipo(tipo)

    elif opcion == 2:
        while True:
            try:
                minimo = int(input("precio minimo: "))
                maximo = int(input("precio maximo: "))
                if minimo >= 0 and maximo >= 0 and minimo <= maximo:
                    break
                print("debe ingresar valores validos.")
            except:
                print("debe ingresar valores enteros.")
        busqueda_precio(minimo, maximo)
    
    elif opcion == 3:
        seguir = "s"
        while seguir.lower() == "s":
            codigo = input("codigo: ").upper()
            while True:
                try:
                    nuevo_precio = int(input("nuevo precio: "))
                    if nuevo_precio > 0:
                        break
                    print("precio invalido.")
                except:
                    print("debe ingresar un numero entero.")
            if actualizar_precio(codigo, nuevo_precio):
                print("precio actualizado.")
            else:
                print("el codigo no existe")
            seguir = input("¿Desea actualizar otro precio (s/n)?")

    elif opcion == 4:
        codigo = input("ingrese el codigo del arreglo: ")
        nombre = input("ingrese el nombre: ")
        tipo = input ("ingrese el tipo de ramo: ")
        color_principal = input ("ingrese el color principal: ")
        tamaño = input ("ingrese Tamaño (S/M/L): ")
        tarjeta = input ("ingrese incluye tarjeta? (s/n): ")
        temporada = input ("ingrese la temporada: ")
        try:
            precio = int(input("ingrese el precio: "))
            unidades = int(input("ingrese las unidades: "))
        except:
            print("precio o unidad invalido.")
            continue

        if not validar_codigo(codigo):
            print("codigo invalido.")
        elif not validar_texto(nombre):
            print("titulo invalido")
        elif not validar_texto(tipo):
            print("plataforma invalida")
        elif not validar_texto(color_principal):
            print("genero invalido")
        elif not validar_tamaño(tamaño):
            print("clasificacion invalida")
        elif not validar_incluye_tarjeta(tarjeta):
            print("multiplayer invalido")
        elif not validar_texto(temporada):
            print("editor invalido")
        elif not validar_precio(precio):
            print("precio invalido")
        elif not validar_unidades(unidades):
            print("unidades invalido")
        else:
            if agregar_arreglo(codigo, nombre, tipo, color_principal, tarjeta, tamaño, unidades, precio, temporada):
                print("Arreglo agregado")
            else:
                print("El codigo ya existe")
            
    elif opcion == 5:
        codigo = input("ingrese el codigo del arreglo: ")
        if eliminar_arreglo(codigo):
            print("arreglo eliminado")
        else:
            print("el codigo no existe")

    elif opcion == 6:
        print("programa finalizado")
    else:
        print("debe seleccionar una opcion valida")