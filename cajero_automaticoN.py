##BIBLIOTECAS
import time
import os


##FUNCIONES
#CREAR BASE DE DATOS HISTORIAL
def crear_historial_nuevo(usuario):

    with open(r"C:/Proyects/cajero_automatico/historiales/" + str(usuario) + ".txt", "x") as f:
        f.close()

def añadir_a_historial(transferencia, modo, historial):

    if modo == 1:

        transferencia = "Se ingreso:" + str(transferencia)
        historial.append(transferencia)
        return historial
    
    if modo == 0:

        transferencia = "Se retiro:" + str(transferencia)
        historial.append(transferencia)
        return historial
        
def historial_a_basedatos (usuario, historial):

    for i in range (0, len(historial)):

        historial[i] = historial[i] + "\n"

    with open(r"C:/Proyects/cajero_automatico/historiales/" + str(usuario) + ".txt", "r+") as f:
        f.writelines(historial)

def leer_historial_de_basedatos (usuario):

    historial = []

    with open(r"C:/Proyects/cajero_automatico/historiales/" + str(usuario) + ".txt", "r+") as f:
        historialBeta = f.readlines()

    for i in historialBeta:
        historial.append(i.strip())
    return historial

        
    
#REFRESCAR BASE DATOS
def refrescar_base_datos ():

    global contraseñas
    global usuarios
    global saldoUsuarios

    with open(r"C:\Proyects\cajero_automatico\codigos.txt", "r") as f:
        contraseñasBETA = f.readlines()
    with open(r"C:\Proyects\cajero_automatico\usuarios.txt", "r") as f:
        ususariosBETA = f.readlines()
    with open(r"C:\Proyects\cajero_automatico\saldo.txt", "r") as f:
        saldoBETA = f.readlines()

    contraseñas = []
    usuarios = []
    saldoUsuarios = []
    for i in contraseñasBETA:
        contraseñas.append(i.strip())
    for i in ususariosBETA:
       usuarios.append(i.strip())
    for i in saldoBETA:
        saldoUsuarios.append(i.strip())

##FUNCIONES DE REGISTRO
#MENU 
def menu_registrarse ():

    print ("Cargando menu de registro...")
    time.sleep(0.4)

    os.system("cls")

    print ("Ingrese un usuario y codigo para registrarse")
    usuario = input("usuario >")
    contraseña = input("codigo >")

    return usuario, contraseña,

def comprobar_usuario_nuevo (usuarioN, listaUsuario):

    for i in listaUsuario:

        if i == usuarioN:

            break
            return False
        
        else:

            return True
            
#AÑADIR DATOS NUEVOS A BASE DE DATOS
def registrarse (usuarioN, contraseñaN):

    with open(r"C:\Proyects\cajero_automatico\codigos.txt", "a") as f:
        contraseñaN = str(contraseñaN) + "\n"
        f.write(contraseñaN)
    with open(r"C:\Proyects\cajero_automatico\usuarios.txt", "a") as f:
        usuarioN = str(usuarioN) + "\n"
        f.write(usuarioN)
    with open("C:\Proyects\cajero_automatico\saldo.txt", "a") as f:
        f.write("0\n")


#MENU INICIO SESION
def menu_inicio_Sesion ():

    print ("Cargando menu de Inicio de sesion...")
    time.sleep(0.4)

    os.system("cls")

    print ("Ingrese su usuario y codigo para iniciar sesion")
    usuario = input("usuario >")
    contraseña = input("codigo >")
    print ("Comprobacion de credenciales...")
    time.sleep(0.7)
    return usuario, contraseña

def iniciar_sesion_comprobacion (usuario, contraseña, listaUsuario, listaContraseña):

    for i in range (0, len(listaUsuario)):

        if listaUsuario[i] == usuario:
            indiceComprobacion = i
            break
    
    if contraseña == listaContraseña[indiceComprobacion]:

        print ("Inicio de sesion logrado exitosamente")
        return True
    
    else: 
        
        print ("Fallo en la comprobacion de credenciales")
        return False
    

def encontrar_indice (usuario, listaUsuario):

    for i in range (0, len(listaUsuario)):

        if listaUsuario[i] == usuario:
            IndiceComprobacion = i
            break

    return IndiceComprobacion


##Encontrar saldo
def saldo (saldoUsuarios, indiceComprobacion):
    
    saldoActual = saldoUsuarios[indiceComprobacion]
    return saldoActual

def saldo2 (saldo, saldoUsuarios):

    for i in range (0, len(saldoUsuarios)):
        if saldoUsuarios[i] == saldo:
            num = i
            break
    return num

#INGRESAR O RETIRAR SALDO
def suma_saldo (monto, saldo, modo):

    if 0 > monto or monto == 0:

        print ("ERROR")
        time.sleep(0.2)
        print ("Cantidad Ingresada invalida")

    else:
        
        saldo = float(saldo)

        if modo == 0:

            saldo = saldo + monto
            return saldo
    
        elif modo == 1:

            if monto > saldo:

                time.sleep(0.2)
                print ("Saldo insuficiente")
                time.sleep(0.3)
        
            else:

                saldo = saldo - monto
                return saldo

#GUARDAR SALDO EN BASE DE DATOS
def saldo_base_datos (saldo, listaSaldo, posicionSaldo):

    listaSaldo[posicionSaldo] = str(saldo)
    for i in range (0, len(listaSaldo)):

       listaSaldo[i] = str(listaSaldo[i]) + "\n"

    with open("C:\Proyects\cajero_automatico\saldo.txt", "w") as f:
        f.writelines(listaSaldo)
    
    return listaSaldo
  
#MENU PRINCIPAL
def menu ():


    os.system("cls")

    print ("="*29)
    print ("      CAJERO AUTOMATICO")
    print ("="*29)
    print ("1.Ingresar \n2.Retirar \n3.Ver historial \n4.Volver al menu de inicio de sesion \n5.Salir")

##FUNCIONES DE ADMIN
def menu_admin ():

    print ("="*29)
    print ("    ADMIN")
    print ("="*29)
    print ("1.Ver Usuarios \n2.Eliminar usuarios \n3.Buscar usuario especifico \n4.Cambiar saldo de usuarios \n5.Salir")
    eleccion = input(">")
    return eleccion

def ver_usuarios (Usuarios, SaldoUsuarios):

    for i in range (0, len(usuarios)):

        print ("Usuario", i + 1 + ":", usuarios[i])
        print ("Saldo:", saldoUsuarios[i])









##VARIABLES PRINCIPALES
UsuarioActual = ""
SaldoActual = ""
verificacion1 = True
usuarioAdmin = "admin"
contraseñaAdmin = "admin"
admin_mode = False

#ACCEDER A LA BASE DE DATOS
with open(r"C:\Proyects\cajero_automatico\codigos.txt", "r") as f:
    contraseñasBETA = f.readlines()
with open(r"C:\Proyects\cajero_automatico\usuarios.txt", "r") as f:
    ususariosBETA = f.readlines()
with open(r"C:\Proyects\cajero_automatico\saldo.txt", "r") as f:
    saldoBETA = f.readlines()

#LISTAS PREPARADAS
contraseñas = []
usuarios = []
saldoUsuarios = []
Historial_usuarios = []
for i in contraseñasBETA:
    contraseñas.append(i.strip())
for i in ususariosBETA:
    usuarios.append(i.strip())
for i in saldoBETA:
    saldoUsuarios.append(i.strip())



##INICIO CODIGO
while verificacion1 == True:

    os.system("cls")
    print ("Cajero Automatico")
    time.sleep(0.3)
    print ("1.Registrarse \n2.Iniciar Sesion \n3.Salir")
    respuesta1 = input(">")

    ##Registrarse
    if respuesta1 == "1":

        UsuarioActual, contraseña = menu_registrarse()

        if comprobar_usuario_nuevo(UsuarioActual, usuarios) == True:

            registrarse(UsuarioActual, contraseña)
            refrescar_base_datos()
            crear_historial_nuevo(UsuarioActual)
            print ("Registro exitoso")
            print ("Entrando al menu....")
            time.sleep(0.3)

            verificacion2 = True
            verificacion1 = False

        else:

            print ("Usuario ya existente, intente con otro nombre")
            time.sleep(0.4)
            verificacion1 = True
            verificacion2 = False

    ##Iniciar sesion
    elif respuesta1 == "2":

        UsuarioActual, contraseña = menu_inicio_Sesion()

        if UsuarioActual == usuarioAdmin and contraseña == contraseñaAdmin:

            print ("Entrando al panel de admin...")
            time.sleep(0.4)
            admin_mode = True
            UsuarioActual = "admin"
            SaldoActual = 999999999
            verificacion2 = False
            verificacion1 = False
        
        else:

            verificacion2 = iniciar_sesion_comprobacion(UsuarioActual, contraseña, usuarios, contraseñas)
            if verificacion2 == True:
                verificacion1 = False
    
    elif respuesta1 == "3":

       

        verificacion1 = False
        verificacion2 = False


indice = encontrar_indice(UsuarioActual, usuarios)
SaldoActual = saldo(saldoUsuarios, indice)
posicionSaldo = saldo2(SaldoActual, saldoUsuarios)
Historial_usuarios = leer_historial_de_basedatos(UsuarioActual)

while verificacion2 == True:

    menu()
    print ("Saldo:" + str(SaldoActual))
    eleccion1 = input(">")

    if eleccion1 == "1":

        print ("Ingrese el monto a depositar")
        monto = float(input(">"))
        SaldoActual = suma_saldo(monto, SaldoActual, 0)
        Historial_usuarios = añadir_a_historial(monto, 1, Historial_usuarios)
        saldo_base_datos(SaldoActual, saldoUsuarios, indice)


        print ("Operacion realizada exitosamente")
        print ("Saliendo al menu de inicio...")
        time.sleep(0.3)

    elif eleccion1 == "2":

        print ("Ingrese el monto a retirar")
        monto = float(input(">"))
        SaldoActual = suma_saldo(monto, SaldoActual, 1)
        Historial_usuarios = añadir_a_historial(monto, 0, Historial_usuarios)
        saldo_base_datos(SaldoActual, saldoUsuarios, posicionSaldo)

        print ("Operacion realizada exitosamente")
        print ("Saliendo al menu de inicio...")
        time.sleep(0.3)
    
    elif eleccion1 == "3":

        os.system("cls")

        for i in range (0, len(Historial_usuarios)):

            print (Historial_usuarios[i])

        pedo = input("Presione enter para salir de esta pantalla")


    if eleccion1 == "5":

        print ("Saliendo del programa...")
        historial_a_basedatos(UsuarioActual, Historial_usuarios)
        time.sleep(0.3)
        verificacion2 = False

while admin_mode == True:

    print ()
        
        


    

  
    

    
        


