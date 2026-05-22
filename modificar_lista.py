def agregar_heroe_a_lista(lista):
    '''
    Brief:
        pide datos al usuario para agregar
        una sub lista a unaa lista.
    Parametros:
        lista(lista): lista de listas.
    Retorna:
        None: no devuelve valores, imprime en pantalla.
    '''
        
    nombre = input('Ingrese el nombre del heroe:')
    while nombre == '':
        print('-----ERROR-----')
        nombre = input('Ingrese un nombre valido:')

    identidad = input('Ingrese la identidad del heroe:')
    while identidad == '':
        print('-----ERROR-----')
        identidad = input('Ingrese una identidad valida:')

    empresa = input('Ingrese la empresa del heroe (Marvel Comics / DC Comics):')
    while empresa != 'Marvel Comics' and empresa != 'DC Comics':
        print('-----ERROR-----')
        empresa = input('Ingrese empresa valida (Marvel Comics / DC Comics):')

    altura = float(input('Ingrese la altura del heroe en cm:'))
    while altura < 1:
        print('-----ERROR-----')
        print('La altura debe ser mayor a 0')
        altura = float(input('Ingrese la altura del heroe en cm:'))

    peso = float(input('Ingrese el peso del heroe en kg:'))
    while peso < 1:
        print('-----ERROR-----')
        print('El peso debe ser mayor a 0')
        peso = float(input('Ingrese el peso del heroe en kg:'))

    genero = input('Ingrese el genero del heroe (male / female / non binary):')
    while genero != 'male' and genero != 'female' and genero != 'non binary':
        print('-----ERROR-----')
        genero = input('Ingrese genero valido (male / female / non binary):')
    if genero == 'male':
        genero = 'M'
    elif genero == 'female':
        genero = 'F'
    elif genero == 'non binary':
        genero = 'NB'

    colores_ojos = ['blue','green','brown','red','yellow','black','gray']

    color_ojos = input('Ingrese el color de ojos del heroe en ingles:')

    valido = False

    for i in colores_ojos:
        if color_ojos == i:
            valido = True

    while valido == False:
        print('-----ERROR-----')
        color_ojos = input('Ingrese color valido:')

        valido = False
        for i in colores_ojos:
            if color_ojos == i:
                valido = True

    colores_pelo = ['blue','green','brown','red','black','gray','blond','none']

    color_pelo = input('Ingrese el color de pelo del heroe en ingles:')

    valido = False

    for i in colores_pelo:
        if color_pelo == i:
            valido = True

    while valido == False:
        print('-----ERROR-----')
        color_pelo = input('Ingrese color valido:')

        valido = False
        for i in colores_pelo:
            if color_pelo == i:
                valido = True

    fuerza = int(input('Ingrese la fuerza del heroe:'))
    while fuerza < 1:
        print('-----ERROR-----')
        print('La fuerza debe ser mayor a 0')
        fuerza = int(input('Ingrese la fuerza del heroe:'))

    lista_inteligencia = ['low', 'average', 'good', 'high', 'genius']

    inteligencia = input(f'Ingrese el IQ del heroe ({lista_inteligencia}):')

    valido = False

    for i in lista_inteligencia:
        if inteligencia == i:
            valido = True

    while valido == False:
        print('-----ERROR-----')
        inteligencia = input(f'Ingrese IQ valido {lista_inteligencia}:')

        valido = False
        for i in lista_inteligencia:
            if inteligencia == i:
                valido = True

    heroe = [nombre, identidad, empresa, altura, peso, genero, color_ojos, color_pelo, fuerza, inteligencia]
    lista.append(heroe)
    print('-----HEROE AGREGADO EXITOSAMENTE-----')



def borrar_heroe(lista):
    '''
    Brief:
        Se le piden datos al usuario para encontrar
        un elemento en una lista y removerlo.
    Parametros:
        lista(lista): lista de listas.
    Retorna:
        None: no devuelve valores, imprime en pantalla.
    '''

    encontrado = False

    nombre = input('Ingrese el nombre del heroe a eliminar:')


    while encontrado == False:

        for i in lista:

            if i[0] == nombre:
                lista.remove(i)
                print('-----HEROE ELIMINADO-----')
                encontrado = True
                break

        
        if encontrado == True:
            break
        else:
            print('No se encontró el héroe')
            nombre = input('Ingrese nombre de heroe valido:')
