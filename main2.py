import os, colorama
#Catalago de las tiendas con una biblioteca y matrices anidadas
cat={
    "El mata vacas":{
        "Productos": [
            ["Nombre","Precio"],
            ["Carne de res", 15000],
            ["Longaniza", 10000],
            ["Centro de cadera", 17000],
        ]
    },
    "MedicinaJuly":{
        "Productos": [
            ["Nombre","Precio"],
            ["tableta de Acetaminofem",3500],
            ["Aspirina",700],
            ["tableta de ibuprofeno",4000],
        ]
    },
    "Flores Luna":{
        "Productos": [
            ["Nombre","Precio"],
            ["Ramo de Tulipanes",15000],
            ["Ramo de girasoles",20000],
            ["Ramo de margaritas",8000],
        ]
    },
    "Juan":{
        "Productos": [
            ["Nombre","Precio"],
            ["Ramo de Juan",15000],
            ["Ramo de Juan",20000],
            ["Ramo de juan",8000],
        ] 
    }
}
#Creamos una cola para los pedidos
cola_pedidos=list()
#variables para datos del usuario
nombre_usuario=str
num_pedido=int
#Funcion para limpiar la pantalla
def limpiar():
    os.system("cls")
#Menu principal de localApp
def menu_principal():
    limpiar()
    print(colorama.Back.RESET + colorama.Fore.CYAN + """
    \nBienvenido a localApp

    \nInicio de sesion

    1. Comprador
    2. Vendedor
    3. Repartidor
    """)
    m=int(input(colorama.Back.RESET + colorama.Fore.CYAN + "A que usuario deseas ingresar: "))
    limpiar()

    if m==1:
        menu_comprador()  
#Menu para rol de comprador
def menu_comprador():
    print("""
    Buen dia señor@ que deseas hacer hoy!

    1. Tiendas disponibles.
        ¿eseas ver el catalogo de nuestras tiendas disponibles ahora mismo?

    2. informacion sobre tus Pedidos.
        Deseas saber donde va tu pedido.

    3. Perfil.
        desde aqui podras editar tu perfil.

    4. Servicio al cliente.
        Contactanos para mas ayuda .

    5. Volver al menu anterior.

    """)
    global m_c
    m_c=int(input(colorama.Back.RESET + colorama.Fore.CYAN+"Ingrese su opcion: "))
    limpiar()
    if m_c==1:
        menu_tienda()
    elif m_c==5:
        menu_principal()
#menu para la seccion de tiendas
def menu_tienda():
        #Muestra las tiendas disponibles
        print(colorama.Back.RESET + colorama.Fore.BLUE+"\n Tiendas disponibles \n")
        i=0
        for tienda in cat:
            i=i+1
            print (i, tienda)
        m_t=int(input(colorama.Back.RESET + colorama.Fore.BLUE+"\n Ingrese la tienda donde quieres comprar: "))
        i=0
        #Despliega los productos de la tienda seleccionada 
        while i<=m_t:
            for tienda, productos in cat.items():
                i=i+1
                if i==m_t:
                    limpiar()
                    i2=0
                    print (colorama.Back.RESET + colorama.Fore.MAGENTA + tienda)
                    print ("")
                    for producto in productos["Productos"]:
                        if i2==0:
                            print (colorama.Back.RESET + colorama.Fore.MAGENTA +"=================================")
                            print ("|",producto,"         |")
                            print ("=================================")
                            i2=1+i2
                        else:
                            print (i2,". ",producto)
                            i2=1+i2
                    #el usuario ingresa que producto y la cantidad que quiere pedir
                    compra_pro=int(input(colorama.Fore.MAGENTA +"\n Ingrese el producto que quieras comprar: "))
                    compra_cant=int(input(colorama.Back.RESET + colorama.Fore.MAGENTA +"\n Ingresa la cantidad de productos que quieres comprar: "))

                    #se guarda el registro de la compra en una lista de cola llamada "cola_pedidos"
                    matriz_producto=cat[tienda]["Productos"]
                    pedido_full = "usuario:{}, num_pedido:{}, producto:{}, cantidad:{}".format(nombre_usuario, num_pedido, matriz_producto[compra_pro], compra_cant)
                    cola_pedidos.append(pedido_full)
                    
                    #un mensaje de confirmacion de la compra
                    print(colorama.Back.RESET + colorama.Fore.MAGENTA + "\n Su compra se realizo con exito.")
                    print(cola_pedidos)

                elif i!=m_t:
                    continue

menu_principal()
