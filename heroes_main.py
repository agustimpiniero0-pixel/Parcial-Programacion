from lista_de_heroes import *
from genero import defenir_genero
from menu import menu_opciones
from  modificar_lista import *
from ordenar_lista import ordenar_lista_heroes
from buscar_en_lista import *

genero = defenir_genero()

if genero == 'hombre':
    print('-----BIENVENIDO-----')
elif genero == 'mujer':
    print('-----BIENVENIDA-----')
else:
    print('-----BIENVENIDE-----')

menu = menu_opciones()

while True:

    if menu == '0':
        print('CERRANDO PROGRAMA...')
        break
        
    elif menu == '1':
        mostrar_lista(lista_heroes)
    
    elif menu == '2':
        agregar_heroe_a_lista(lista_heroes)
    
    elif menu == '3':
        borrar_heroe(lista_heroes)
    
    elif menu == '4':
        ordenar_lista_heroes(lista_heroes)
    
    elif menu == '5':
        heroe_alto(lista_heroes)
    
    elif menu == '6':
        heroe_fuerte(lista_heroes)
    
    else:
        heroe_delgado(lista_heroes)

    menu = menu_opciones()


    


