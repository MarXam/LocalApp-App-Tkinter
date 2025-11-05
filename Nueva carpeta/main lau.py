from tkinter import *

#Catalago de las tiendas con una biblioteca y matrices anidadas
cat={
    "el mata vacas":{
        "Productos": [
            ["Carne de res", 15000],
            ["Longaniza", 10000],
            ["Centro de cadera", 17000],
        ]
    },
    "MedicinaJuly":{
        "Productos": [
            ["Acetaminofem",3500],
            ["Aspirina",700],
            ["ibuprofeno",4000],
        ]
    },
    "Flores Luna":{
        "Productos": [
            ["Ramo de Tulipanes",15000],
            ["Ramo de girasoles",20000],
            ["Ramo de margaritas",8000],
        ]
    },
    "Juan":{
        "Productos": [
            ["Ramo de Juan",15000],
            ["Ramo de Juan",20000],
            ["Ramo de juan",8000],
        ] 
    }
}


def menu_principal():
    global main
    main=Tk()
    main.geometry("400x700")
    main.title("LocalApp")
    main.configure(bg="#146ED5")
    main.resizable(0,0)

    saludo = Label(main, text= "Bienvenido a LocalApp", bg="#23CAB0", fg="white", relief="groove", width=20, height=3)

    usuario = Label(main, text= "Elige tu usuario", bg="#23CAB0", fg="white", relief="groove", width=15, height=3)
    
    comprador = Button(main, text=" Comprador ",bd=5, relief="groove", bg="#23CAB0", fg="white", cursor="hand2", width=15, height=2, command=menu_usuario)

    vendedor = Button(main, text=" vendedor ", bd=5, relief="groove", bg="#23CAB0", fg="white", cursor="hand2", width=15, height=2)

    repartidor = Button(main, text=" repartidor ", bd=5, relief="groove", bg="#23CAB0", fg="white", cursor="hand2", width=15, height=2)

    saludo.pack(side="top")
    saludo.place(x=140, y=20)

    usuario.pack(side="top")
    usuario.place(x=155, y=130)

    comprador.pack(padx=10, pady=10)
    comprador.place(x=150, y=250)

    vendedor.pack(padx=10, pady=10)
    vendedor.place(x=150, y=325)

    repartidor.pack(padx=10, pady=10)
    repartidor.place(x=150, y=400)

    main.mainloop()

def menu_usuario():
    global usuario 
    usuario = Toplevel(main)
    usuario.geometry("400x700")
    usuario.title("LocalApp")
    usuario.configure(bg="#971FAC")
    usuario.resizable(0,0)

    perfil_1 = Label(usuario, text="perfil del comprador", bg="#273746", fg="white", relief="groove", width=20, height=3)

    tiendas = Button(usuario, text="Ver tiendas disponibles",bd=5, relief="groove", bg="#273746", fg="white", cursor="hand2", width=55, height=2, command=catalogo_del_cliente)

    pedidos = Button(usuario, text=" Pedidos ",bd=5, relief="groove", bg="#273746", fg="white", cursor="hand2", width=55, height=2)

    perfil = Button(usuario, text=" Perfil ",bd=5, relief="groove", bg="#273746", fg="white", cursor="hand2", width=55, height=2)

    cliente = Button(usuario, text="Atencion al cliente",bd=5, relief="groove", bg="#273746", fg="white", cursor="hand2", width=55, height=2)

    regresar = Button(usuario, text="Regresar",bd=5, relief="groove", bg="#273746", fg="white", cursor="hand2", width=15, height=2, command=volver_ventana)

    perfil_1.pack(side="top")
    perfil_1.place(x=130, y=20)

    tiendas.pack()
    tiendas.place(x=0, y=150)

    pedidos.pack(padx=10, pady=10)
    pedidos.place(x=0, y=250)

    perfil.pack(padx=10, pady=10)
    perfil.place(x=0, y=350)

    cliente.pack(padx=10, pady=10)
    cliente.place(x=0, y=450)

    regresar.pack(padx=10, pady=10)
    regresar.place(x=150, y=600)

    if(usuario):
        main.withdraw()

        usuario.mainloop()

def volver_ventana():
    main.iconify()
    main.deiconify()
    usuario.destroy()

def catalogo_del_cliente():
    global catalo
    catalo = Toplevel(main)
    catalo.geometry("400x700")
    catalo.title("LocalApp")
    catalo.configure(bg="#146ED5")
    catalo.resizable(0,0)

    Tiendas = Label(catalo, text="Estas son las tiendas disnponibles", bg="#23CAB0", fg="white", relief="groove", width=50, height=3)
    Tiendas.pack(pady=15)

    boton_regresar = Button(catalo, text="Regresar",bd=5, relief="groove", bg="#23CAB0", fg="white", cursor="hand2", width=15, height=2)
    boton_regresar.pack(padx=10, pady=10)
    boton_regresar.place(x=150, y=600)


    if(catalo):
        usuario.withdraw()

    def abrir_ventana(tienda):
        ventana_secundaria = Toplevel()
        ventana_secundaria.title(tienda)
        ventana_secundaria.geometry("400x500")
        ventana_secundaria.configure(bg="#146ED5")
        ventana_secundaria.resizable(0,0)

        if(abrir_ventana):
            catalo.withdraw()

        productos = cat[tienda]["Productos"]
        for producto_info in productos:
            nombre = producto_info[0]
            precio = producto_info[1]
            boton_producto = Button(ventana_secundaria, text=f"{nombre} - ${precio}", bd=5, relief="groove", bg="#23CAB0", fg="white", cursor="hand2", width=55, height=3)
            boton_producto.pack(pady=25)

        boton_regresar = Button(ventana_secundaria, text="Regresar",bd=5, relief="groove", bg="#23CAB0", fg="white", cursor="hand2", width=15, height=2, command=ventana_secundaria.destroy)
        boton_regresar.pack(pady=10)
        boton_regresar.place(x=150, y=380)

    for tienda in cat:
        nombre_tienda = tienda
        boton_tienda = Button(catalo, text=nombre_tienda, bd=5, relief="groove", bg="#23CAB0", fg="white", cursor="hand2", width=55, height=3, command=lambda tienda=tienda: abrir_ventana(tienda))
        boton_tienda.pack(pady=25)



menu_principal()
















"""
etiqueta = tk.Label(ventana_principal, text = "Bienvenido a LocalApp")
etiqueta.pack()#(side=tk.BOTTOM) / (fill = tk.Y, expand = True) / (fill = tk.BOTH, expand = True)
etiqueta_2 = tk.Label(ventana_principal_principal, text = "escoje un usuario")
etiqueta_2.pack()
def etiqueta_2 ():
    print("Sexo duro cazaputas69")
boton_1 = tk.Button(ventana_principal, text = "comprador", command = etiqueta_2)
boton_1.pack() 
"""