from Gato import Gato
from Perro import Perro

while True:
    print("Seleccione una opción:")
    print("1. Crear un Perro")
    print("2. Crear un Gato")
    print("3. Salir")
    opcion = input("Ingrese el número de la opción deseada: ")

    if opcion == "1":
        nombre = input("Ingrese el nombre del perro: ")
        edad = int(input("Ingrese la edad del perro: "))
        raza = input("Ingrese la raza del perro: ")
        perro = Perro(nombre, edad, raza)
        print(perro.describir())
        perro.hacer_sonido()
        perro.ladrar()
        objeto = input("Ingrese un objeto para que el perro busque: ")
        perro.buscar(objeto)

    elif opcion == "2":
        nombre = input("Ingrese el nombre del gato: ")
        edad = int(input("Ingrese la edad del gato: "))
        raza = input("Ingrese la raza del gato: ")
        gato = Gato(nombre, edad, raza)
        print(gato.describir())
        gato.hacer_sonido()
        gato.arañar()

    elif opcion == "3":
        print("Saliendo del programa.")
        break

    else:
        print("Opción no válida. Por favor, intente de nuevo.")