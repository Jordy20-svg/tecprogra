from Animal import Animal
class Gato(Animal):
    def __init__(self, nombre, edad, raza):
        super().__init__(nombre, edad, "Gato")
        self.raza = raza

    def hacer_sonido(self):
        print("Miau")

    def describir(self):
        descripcion_animal = super().describir()
        return f"{descripcion_animal} Es de raza {self.raza}."
    def arañar(self):
        print(f"{self.nombre} está arañando!")