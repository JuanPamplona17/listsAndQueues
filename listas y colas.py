import os

# función que muestra un menu para seleccionar un metodo


def menu_1():
    os.system('clear')
    print(
        '''
           Que estructura quiere ver.
        ----------------------------------
        |1. Estructura de Pilas.         |
        |2. Estructura de colas.         |
        |3. salir.                       |
        ----------------------------------
        '''
    )


# función que muestra un menu para las acciones de los metodos
def menu_2():
    os.system('clear')
    print(
        '''
        ---------------------------------------------------------------------
        |Seleccione una opción:                                             |
        |                                                                   |
        |1. Ver el número de elementos                                      |
        |2. Añadir un elemento.                                             |
        |3. Ver y retirar el elemento superior.                             |
        |4. Ver el elemento superior sin retirarlo.                         |
        |5. Devuelve sierto si la pila esta sin elementos o falso en caso   |
        |   de que contenga alguno.                                         |
        |6. Elimina todos los elementos.                                    |
        |7. Salir.                                                          |
        ---------------------------------------------------------------------
        '''
    )


lista = []


# metodo de pila
def metodo_pila():
    menu_option = 0
    while menu_option != 7:
        menu_2()
        menu_option = int(input("inserta una opción del menu: "))

        if menu_option == 1:
            print(
                f"\nel nùmero de elementos de la pila es: {len(lista)} -> {lista}")
            input("\npresiona enter para continuar")

        elif menu_option == 2:
            new_element = input(
                "\ndigite el valor que quiere añadir a la pila: ")
            lista.append(new_element)

        elif menu_option == 3:
            top_element = lista.pop()
            print(f"\nel elemento superior de la pila es: {top_element}")
            input("\npresiona enter para continuar")

        elif menu_option == 4:
            print(f"\nel elemento superior de la pila es {lista[-1]}")
            input("\npresiona enter para continuar")

        elif menu_option == 5:
            if len(lista) == 0:
                print("\nTrue")
            else:
                print("\nFalse")
            input("\npresiona enter para continuar")

        elif menu_option == 6:
            print(lista.clear())
            input("\npresiona enter para continuar")

        elif menu_option == 7:
            pass


# metodo de cola
def metodo_cola():
    menu_option = 0
    while menu_option != 7:
        menu_2()
        menu_option = int(input("inserta una opción del menu: "))

        if menu_option == 1:
            print(
                f"\nel nùmero de elementos de la cola es: {len(lista)} -> {lista}")
            input("\npresiona enter para continuar")

        elif menu_option == 2:
            new_element = input(
                "\ndigite el valor que quiere añadir a la cola: ")
            lista.append(new_element)

        elif menu_option == 3:
            top_element = lista.pop(0)
            print(f"\nel elemento superior de la cola es: {top_element}")
            input("\npresiona enter para continuar")

        elif menu_option == 4:
            print(f"\nel elemento superior de la cola es {lista[0]}")
            input("\npresiona enter para continuar")

        elif menu_option == 5:
            if len(lista) == 0:
                print("\nTrue")
            else:
                print("\nFalse")
            input("\npresiona enter para continuar")

        elif menu_option == 6:
            print(lista.clear())
            input("\npresiona enter para continuar")

        elif menu_option == 7:
            pass


menu_option = 0

while menu_option != 3:
    menu_1()
    menu_option = int(input("Ingrese una opción: "))
    if menu_option == 1:
        metodo_pila()
    elif menu_option == 2:
        metodo_cola()
    elif menu_option == 3:
        pass
