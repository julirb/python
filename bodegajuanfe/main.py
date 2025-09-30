 

#Creando variables y ciclos en python
menuOpciones=0

#Pasos para crear una lista
#1. Se crea la variable y se iguala a corchetes

while menuOpciones != 5:
    print("Bienvenido a bodegas JuanFE")
    print("***************************")

    print("1. Digita 1 para agregar un producto a la bodega: ")
    print("2. Digita 2 para ver todos los productos de la bodega: ")
    print("3. Diigta 3 para calcular el costo total de la bodega: ")

    menuOpciones=int(input("\nDigita una opcion: "))

    if menuOpciones == 1:
        print("🏗  comenzaremos a registrar un producto: \n")

        #Un producto es un diccionario (objeto)
        #Pasos para crear un escenario
        #1.Creamos la  varieble utilizando llaves 
        diccionarioproducto={}
        #2.Agregamos valores y llaves al diccionario
        diccionarioproducto["id"]=int(input("Digita el id del producto:"))
        diccionarioproducto["nombre"]=input("Digita el nombre del producto:")
        diccionarioproducto["descripcion"]=input("Digita la descripcion del producto:")
        diccionarioproducto["precioUnitario"]=(input("Digita el precio unitario del producto:"))
        diccionarioproducto["cantidadBodega"]=(input("Digita la cantidad del producto en bodega:"))
        diccionarioproducto["fotografia"]=input("Digita la fotografia del producto:")
        diccionarioproducto["marca"]=input("Digita la marca del producto:")

        #3. Agregando un diccionario a una lista
        listaProductos.append(diccionarioproducto)
        print("\n Existo agregando el producto \n")

    elif menuOpciones ==2:
        print("💾  revisaremos nuestro inventario: \n")
    elif menuOpciones ==3:
        print("➕  estamos calculando: \n")
    else:
        print("😅  aun no contamos con esa opcion... \n")