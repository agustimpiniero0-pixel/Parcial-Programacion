def heroe_alto(lista):

    heroe_mas_alto = lista[0]

    for i in lista:

        if i[3] > heroe_mas_alto[3]:
            heroe_mas_alto = i

    print(f'''
----------
El héroe más alto es:
{heroe_mas_alto[0]}.
Identidad: {heroe_mas_alto[2]}.
Empresa: {heroe_mas_alto[2]}.
ALTURA: {heroe_mas_alto[3]} cm.
Peso: {heroe_mas_alto[4]} kg.
Genero: {heroe_mas_alto[5]}.
Color de ojos: {heroe_mas_alto[6]}.
Color de pelo: {heroe_mas_alto[7]}.
Fuerza: {heroe_mas_alto[8]}.
Inteligencia: {heroe_mas_alto[9]} IQ.
----------
''')



def heroe_delgado(lista):

    heroe_mas_delgado = lista[0]

    for i in lista:

        if i[4] < heroe_mas_delgado[4]:
            heroe_mas_delgado = i

    print(f'''
----------
El héroe más fuerte es:
{heroe_mas_delgado[0]}.
Identidad: {heroe_mas_delgado[2]}.
Empresa: {heroe_mas_delgado[2]}.
Altura: {heroe_mas_delgado[3]} cm.
PESO: {heroe_mas_delgado[4]} kg.
Genero: {heroe_mas_delgado[5]}.
Color de ojos: {heroe_mas_delgado[6]}.
Color de pelo: {heroe_mas_delgado[7]}.
Fuerza: {heroe_mas_delgado[8]}.
Inteligencia: {heroe_mas_delgado[9]} IQ.
----------
''')



def heroe_fuerte(lista):

    heroe_mas_fuerte = lista[0]

    for i in lista:

        if i[8] > heroe_mas_fuerte[8]:
            heroe_mas_alto = i

    print(f'''
----------
El héroe más fuerte es:
{heroe_mas_fuerte[0]}.
Identidad: {heroe_mas_fuerte[2]}.
Empresa: {heroe_mas_fuerte[2]}.
Altura: {heroe_mas_fuerte[3]} cm.
Peso: {heroe_mas_fuerte[4]} kg.
Genero: {heroe_mas_fuerte[5]}.
Color de ojos: {heroe_mas_fuerte[6]}.
Color de pelo: {heroe_mas_fuerte[7]}.
FUERZA: {heroe_mas_fuerte[8]}.
Inteligencia: {heroe_mas_fuerte[9]} IQ.
----------
''')