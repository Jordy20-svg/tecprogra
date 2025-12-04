class Animal:
    def __init__(self, nombre, edad, especie):
        self.nombre = nombre
        self.edad = edad
        self.especie = especie

    def hacer_sonido(self):
        print("El animal hace un sonido")

    def describir(self):
        return f"{self.nombre} es un {self.especie} de {self.edad} años."