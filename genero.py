def defenir_genero():
    '''
    Brief:
        Datos ingresados por el usuario
        definen una variable
    Parametros:
        No recibe parametros.
    Retorna:
        tipo: Una variable de tipo str.
    '''

    genero = input('Ingrese su genero(hombre, mujer, no binario):')
    
    while genero != 'hombre' and genero != 'mujer' and genero != 'no binario':
       
        genero = input('ERROR, ingrese un genero valido (hombre, mujer, no binario):')
    
    return genero