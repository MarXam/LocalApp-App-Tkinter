from tkinter import *

comprador ={"Carniceria": ["El Mata Vacas"], "Farmacia": ["MedicinaJuly"], "floristeria": ["Flores Luna"], "Heladeria": ["Cream Ice"], "panaderia": ["Pan al Piso"], "pizzeria": ["Giorno Pizza"]}
    
def menu_principal():
    global main
    main=Tk()
    main.geometry("400x700")
    main.title("LocalApp")
    main.configure(bg="#146ED5")
    main.resizable(0,0)

    saludo = Label(main, text= "Bienvenido a LocalApp", bg="#23CAB0", fg="white", relief="groove")

    usuario= Label(main, text= "Elige tu usuario", bg="#23CAB0", fg="white", relief="groove")
    
    comprador = Button(main, text=" Comprador ",bd=5, relief="groove", bg="#23CAB0", fg="white", cursor="hand2", width=10, height=2, command=menu_usuario)

    vendedor = Button(main, text=" vendedor ", bd=5, relief="groove", bg="#23CAB0", fg="white", cursor="hand2", width=10, height=2)

    repartidor = Button(main, text=" repartidor ", bd=5, relief="groove", bg="#23CAB0", fg="white", cursor="hand2", width=10, height=2)

    saludo.pack(side="top")
    saludo.place(x=133, y=20)

    usuario.pack(side="top")
    usuario.place(x=150, y=130)

    comprador.pack(padx=10, pady=10)
    comprador.place(x=150, y=200)

    vendedor.pack(padx=10, pady=10)
    vendedor.place(x=150, y=275)

    repartidor.pack(padx=10, pady=10)
    repartidor.place(x=150, y=350)

    main.mainloop()

def menu_usuario():
    global main_user
    main_user= Toplevel()
    main.geometry("400x700")
    main.title("LocalApp")

    Label(menu_usuario, text= "perfil del comprador").pack()
        
    Button(main, text="\n Comprador \n").pack()

    if(menu_usuario):
        menu_principal.withdraw()

    main_user.mainloop()
    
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