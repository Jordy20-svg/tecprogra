from Animal import Animal
class Perro(Animal):
    def __init__(self, nombre, edad, raza):
        super().__init__(nombre, edad, "Perro")
        self.raza = raza

    def hacer_sonido(self):
        print("Guau")

    def describir(self):
        descripcion_animal = super().describir()
        return f"{descripcion_animal} Es de raza {self.raza}."
    
    def ladrar(self):
        print(f"{self.nombre} está ladrando!")
        
    def buscar(self, objeto):
        print(f"{self.nombre} está buscando {objeto}!")