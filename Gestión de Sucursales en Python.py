#importo las funciones necesarias desde el modulo funciones.py
from funciones import *

#lista de productos
productos = ["Arroz", "Fideos", "Leche", "Agua"]   

#matriz de precios por tienda(cada fila corresponde a un producto)
matriz = [
    [30, 29, 28], #arroz
    [35, 30, 33], #fideos         
    [50, 45, 48], #leche
    [25, 20, 22]  #agua
]   #T1 #T2 #T3               

#variable bandera que controla el bucle principal
bandera = True

#bucle principal
while bandera == True:

    #muestro el menu al usuario
    printear_menu()
    opcion = int(input("Ingrese una opcion: "))

    #Validacion del menu principal 
    while opcion <1 or opcion > 4:
        opcion = int(input("Error. Ingrese una opcion: "))

    #1- Elegir tienda para listar precios
    if opcion == 1:
        
        #muestro un mensaje de bienvenida y el submenu de la opcion 1
        printear_bienvenida()
        printear_menu_opcion1()

        #se pide al usuario que ingrese la tienda que desea visitar
        tienda = int(input("Ingrese la tienda que desea visitar: "))

        #Validacion del subMenu opcion 1
        while tienda < 1 or tienda > 4:
            tienda = int(input("Error ingrese una opcion valida (1,2,3,4): "))

        #si la opcion es 1 2 o 3 lista sus productos y precios
        if tienda == 1 or tienda == 2 or tienda ==3:
            listar_prod(tienda, productos, matriz)

            #se valida si el usuario quiere regresar al menu principal o finalizar el programa
            bandera = validar_continuar()      

        #si la opcion es 4 vuelve al menu principal  
        elif tienda == 4:
            bandera = True
    
    #2- Listar productos con el precios más alto y bajo
    elif opcion == 2:
        mostrar_max_min(productos, matriz)

        #se valida si el usuario quiere regresar al menu principal o finalizar el programa
        bandera = validar_continuar()
    
    #3- Mostrar productos ordenados por su precio promedio (menor a mayor)
    elif opcion == 3:
        mostrar_promedios_asc(productos, matriz)

        ##se valida si el usuario quiere regresar al menu principal o finalizar el programa
        bandera = validar_continuar()
    
    #4- Salir
    else:
        #si el usuario decide salir se muestra un mensaje de despedida y finaliza el programa
        bandera = False
        despedida()
