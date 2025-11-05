import os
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
users={
    "2506":{
        "nomb": ["Santiago Arango"],
        "tel": [3214257318],
        "dirreccion": ["Calle 125 32 45"],
        "pay": ["PayPal"],
        "password": ["Fifa123"]
    },
    "3108":{
        "nomb": ["Alex Gutierres"],
        "tel": [3214257318],
        "dirreccion": ["Calle 125 32 45"],
        "pay": ["Efectivo"],
        "password": ["Avocado"]
    },
    "3312":{
        "nomb": ["prueba"],
        "tel": [3214257318],
        "dirreccion": ["Calle 125 32 45"],
        "pay": ["Efectivo"],
        "password": ["123"]
    }
}
#Creamos una cola para los pedidos
cola_pedidos=list()
#Funcion para limpiar la pantalla
def limpiar():
    os.system("cls")
#Menu iniciar sesion
def inicio_sesion():
    limpiar()
    print("Para ingresar debes iniciar sesion")
    global nom_opsension
    nom_opsension= str(input("Ingrese su nombre de usuario: "))
    for iduser,datos in users.items():
        for nombre in datos["nomb"]:
            if nom_opsension==nombre:
                pas_opsension= str(input("Ingrese su contraseña de usuario: "))
                for pas in datos["password"]:
                    if pas_opsension==pas:
                        menu_principal()
                    else:
                        continue
            else: 
                continue
#Menu principal de localApp
def menu_principal():
    limpiar()
    print("""
    \nBienvenido a localApp

    \nInicio de sesion

    1. Comprador
    2. Vendedor
    3. Repartidor
    """)
    m=int(input("A que usuario deseas ingresar: "))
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
    m_c=int(input("Ingrese su opcion: "))
    limpiar()
    if m_c==1:
        menu_tienda()
    elif m_c==2:
        tu_pedido()
    elif m_c==3:
        perfil()
    elif m_c==4:
        about()
    elif m_c==5:
        menu_principal()
#menu para la seccion de tiendas
def menu_tienda():
        #Muestra las tiendas disponibles
        print("\n Tiendas disponibles \n")
        for tienda in cat:
            print (tienda)
        m_t=int(input("\n Ingrese la tienda donde quieres comprar: "))
        i=0 # no eliminar este contador explota todo jajaja
        #Despliega los productos de la tienda seleccionada 

        while i<=m_t:
            for tienda, productos in cat.items():
                i=i+1 
                if i==m_t:
                    limpiar()
                    i2=0
                    print (tienda)
                    print ("")
                    for producto in productos["Productos"]:
                        if i2==0:
                            print ("=================================")
                            print ("|",producto,"         |")
                            print ("=================================")
                            i2=1+i2
                        else:
                            print (i2,". ",producto)
                            i2=1+i2
                    #el usuario ingresa que producto y la cantidad que quiere pedir
                    compra_pro=int(input("\n Ingrese el producto que quieras comprar: "))
                    compra_cant=int(input("\n Ingresa la cantidad de productos que quieres comprar: "))

                    #se guarda el registro de la compra en una lista de cola llamada "cola_pedidos"
                    matriz_producto=cat[tienda]["Productos"]
                    pedido_full = "usuario:{}, num_pedido:{}, producto:{}, cantidad:{}".format(nom_opsension, "2497456", matriz_producto[compra_pro], compra_cant)
                    cola_pedidos.append(pedido_full)

                    #un mensaje de confirmacion de la compra
                    print("\n Su compra se realizo con exito.")

                    #vuelve al menu principal o al menu de las tiendas para comprar
                    v_m=int(input("Quieres comprar mas productos elije el 1, si quiere volver al menu principal selecciona el 2"))
                    if v_m==1:
                        menu_tienda()
                    elif v_m==2:
                        menu_comprador()                
                elif i!=m_t:
                    continue

def perfil():
    limpiar()
    print("Estos son todos tus datos")
    for iduser,datos in users.items():
        for dato in datos["nomb"]:
            if nom_opsension==dato:
                print(datos)
                selec_menu=int(input("Ingrese 1 para cambiar su datos o ingrese el 2 parar volver al menu anterior: "))
                if selec_menu==1:
                    selec_menu2=int(input("Ingrese un numero del 1 al 4 para modificar un dato: "))
                    if selec_menu2==1:
                        users[iduser]["nomb"] = str(input("ingrese su nuevo nombre: "))
                        perfil()
                    elif selec_menu2==2:
                        users[iduser]["tel"] = int(input("ingrese su nuevo telefono: "))
                        perfil()
                    elif selec_menu2==3:
                        users[iduser]["dirreccion"] = str(input("ingrese su nueva direccion: "))
                        perfil()
                    elif selec_menu2==4:
                        users[iduser]["pay"] = str(input("ingrese su nuevo metodo de pago: "))
                        perfil()
                else:
                    menu_comprador()                  

def tu_pedido():
    limpiar()
    print("Actualmente estos son todos los pedidos disponibles")
    print(cola_pedidos)
    select=int(input("Ingrese el numero 1 para volver a ver tu pedido o elije 2 para volver al menu principal: "))
    if select==1:
        tu_pedido()
    elif select==2:
        menu_comprador()

def about():
    print("""
    
    Si nesecitas ayuda sobre nuestra aplicacion puedes comunicarte por los siguientes canales

    Wsp = 321 4568 365

    Correo= arii@localapp.com

    """)
    select=int(input("Ingrese el numero 1 para volver al menu principal"))
    if select==1:
        menu_principal()

inicio_sesion()
