def menu_opciones():
    '''
    Brief:
        Datos ingresados por el usuario
        definen una variable
    Parametros:
        No se ingresan parametros.
    Retorna:
        tipo: Variable tipo str.
    '''

    menu = input('Que desea hacer?\n' \
                '0. Cerrar Programa.\n' \
                '1. Mostrar lista de heroes.\n' \
                '2. Agregar un heroe a la lista.\n' \
                '3. Eliminar un heroe de la lista.\n' \
                '4. Ordenar la lista alfabeticamente.\n' \
                '5. Mostrar heroe mas alto.\n' \
                '6. Mostrar heroe mas fuerte.\n' \
                '7. Mostrar heroe mas delgado.\n' \
                'RESPONDA CON 0,1,2,3,4,5,6 o 7.\n'
                )  

    #while menu != '0' and menu != '1' and menu != '2' and menu != '3' and menu != '4' and menu != '5' and menu != '6' and menu != '7':
    opciones = ['0','1','2','3','4','5','6','7']
    
    valido = False

    for i in opciones:
        if menu == i:
            valido = True

    while valido == False:
        menu = input('-----ERROR-----\n'
                'Ingrese numero valido:\n'
                '0. Cerrar Programa.\n'
                '1. Mostrar lista de heroes.\n'
                '2. Agregar un heroe a la lista.\n'
                '3. Eliminar un heroe de la lista.\n'
                '4. Ordenar la lista alfabeticamente.\n'
                '5. Mostrar heroe mas alto.\n'
                '6. Mostrar heroe mas fuerte.\n'
                '7. Mostrar heroe mas delgado.\n'
                'RESPONDA CON 0,1,2,3,4,5,6 o 7.\n')

        valido = False
        for i in opciones:
            if menu == i:
                valido = True
    
    return menu