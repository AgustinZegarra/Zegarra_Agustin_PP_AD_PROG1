def listar_prod (tienda:int, productos:list, precios:list):

    '''
    Esta función lista los productos junto con sus precios en una tienda específica
    
    Parametros:
    - tienda 1 (int), el numero de la tienda seleccionado
    - productos (list), lista de productos disponibles
    - precios (list), Matriz de precios donde cada fila es un producto y cada columna es el precio en una tienda

    Return: 
    - none, imprime los productos junto con sus precios en la tienda seleccionada
    '''

    tienda_pos = tienda - 1 #El índice de la tienda se ajusta restando 1

    for i in range(len(productos)):
        print(f"{productos[i]} - {precios[i][tienda_pos]}")

def printear_bienvenida ():

    '''
    Muestra un mensaje de bienvenida al usuario.

    Parametros:
    - none

    Return:
    - None, imprime un mensaje dando la bienvenida al usuario.
    '''

    print("\nBienvenido a Coto\n")

def despedida():

    '''
    Muestra un mensaje de despedida al usuario al finalizar el programa

    Parametros:
    - None

    Return:
    - None, La función imprime un mensaje de despedida
    '''

    print("Fin del Programa\n"
          "Gracias por elegirnos siempre")

def printear_menu_opcion1 ():

    '''
    Muestra el submenú con las opciones de sucursales disponibles para que el usuario elija

    Parametros:
    - None

    Return:
    - None, La función imprime en consola el menú de opciones de sucursales
    '''

    print("Eliga una de nuestras sucursales para ver nuestros precios\n" \
    "1- Coto avellaneda\n" \
    "2- Coto Temperley\n" \
    "3- Coto Lomas de Zamora\n"
    "4- Volver\n")

def printear_menu ():

    '''
    Muestra el menú principal con las opciones disponibles para el usuario.

    Parametros:
    - None

    Return :
    - None, La función imprime el menú de opciones
    '''

    print("-----Menu de Opciones-----\n" \
    "1- Elegir tienda para listar precios\n" \
    "2- Listar productos con el precios más alto y bajo \n" \
    "3- Mostrar productos ordenados por su precio promedio (menor a mayor)\n" \
    "4- Salir")

def mostrar_max_min(productos:list, matriz:list):
    
    '''
    Muestra el producto con el precio más alto y el más bajo de todas las tiendas

    Parametros:
    - productos (list): Lista de nombres de productos
    - matriz (list): Matriz de precios, donde cada fila corresponde a un producto y
      cada columna a un precio en una tienda

    Returns:
    - None, La función imprime el nombre del producto con el precio más alto y
      el más bajo en todas las tiendas
    '''

    #inicializamos el precio max y min con los valores de nuestra matriz
    max_precio = matriz[0][0]
    min_precio = matriz[0][0]

    #inicializamos los nombres de los prod correspondiente al precio max y min
    prod_max = productos[0]
    prod_min = productos[0]

    # Recorremos toda la matriz de precios
    for i in range(len(productos)): #itero sobre los productos

        for j in range(len(matriz[i])): #itero por cada tienda

            if matriz[i][j] > max_precio: #si encuentro un precio mayor actualizo el mi variable
                max_precio = matriz[i][j]
                prod_max = productos[i]

            elif matriz[i][j] < min_precio: ##si encuentro un precio menor actualizo el mi variable
                min_precio = matriz[i][j]
                prod_min = productos[i]

    #imprimo los resultados
    print("Producto de mayor precio\n" \
    f"{prod_max} ---> {max_precio}")

    print("Producto de menor precio\n" \
    f"{prod_min} ---> {min_precio}")

def ordenamiento_burbuja_desc (lista1:list, lista2:list):

    '''
    Ordena dos listas de forma paralela utilizando el algotirmo de ordenamiento burbuja en orden descendente

    Parametrss:
    - lista1 (list): Lista de valores que se desea ordenar.
    - lista2 (list): Lista paralela a lista1 que se ordenará siguiendo el mismo orden

    Returns:
    - tupla, Dos listas ordenadas en orden descendente, donde lista1 contiene los elementos ordenados
             y lista2 mantiene su relación con la lista1
    '''

    #recorro las lista1 comparando sus elementos adyacentes
    for i in range(len(lista1)-1):
        for j in range(i + 1, len(lista1)):

            #si el elem i de lista1 es mayor que el elem j de lista1. intercambio 
            if lista1[i] > lista1[j]: 

                #intercambio elem en lista1
                aux = lista1[j] 
                lista1[j] = lista1[i] 
                lista1[i] = aux 
                
                #intercambio elm en lista2
                aux = lista2[j] 
                lista2[j] = lista2[i] 
                lista2[i] = aux 

    return lista1, lista2  

def mostrar_promedios_asc (productos:list, matriz:list):

    '''
    Calcula y muestra los productos ordenados por su precio promedio de menor a mayor

    Parametrs:
    - productos (list): Lista de nombres de productos
    - matriz (list): Matriz de precios, donde cada fila corresponde a un producto y
      cada columna a un precio en una tienda

    Returns:
    - None, La función imprime los productos ordenados por su precio promedio en orden ascendente

    '''

    #inicializo una lista para cada producto
    prod_promedios = [0] * len(productos)

    #recorro productos 
    for i in range(len(productos)):

        suma = 0 #variable para acumular los precios de cada tienda

        #recorro mi matriz por cada tienda
        for j in range(len(matriz[i])):

            suma += matriz[i][j] #sumo los precios de cada tienda

        #realizo el promedio 
        prod_promedios[i] = suma / len(matriz[i])

    #Utilizo la función de ordenamiento burbuja para ordenar los promedios y los productos de menor a mayor
    promedios_ordenados, productos_ordenados = ordenamiento_burbuja_desc(prod_promedios, productos)

    #imprimo encabezado
    print("PRODUCTOS ORDENADOS POR PRECIO PROMEDIO (MENOR A MAYOR)")

    #recorro productos ordenados y printeo su respectivo precio promedio
    for i in range(len(productos_ordenados)):
        print(f"{productos_ordenados[i]} ---> Promedio: ${promedios_ordenados[i]}")

def validar_continuar()->bool:

    '''
    Pregunta al usuario si desea volver al menú principal o salir del programa

    Parametros:
    - None

    Returns:
    - bool, Retorna True si el usuario desea volver al menú, o False si desea salir
    '''

    volver_menu = input("Desea volver al menu? (s/n)")

        #valido respuesta
    while volver_menu != "s" and volver_menu != "n":
            volver_menu = input("Porfavor ingrese una opcion valida. Desea volver al menu? (s/n)")

    if volver_menu == "n":
        bandera = False
        despedida()

    else:
        bandera = True

    return bandera