from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, nome:str =""):
        self.nome = nome

    def emitir_som(self):
        print(f"{self.nome} é {self.__class__.__name__} e está emitindo um som.")


class Pato(Animal):
    def emitir_som(self):
        print(f"{self.nome} acabou de dizer: Quack Quack!") 

class Cachorro(Animal):
    def emitir_som(self):
        print(f"{self.nome} acabou de dizer: AU AU AU!")

class Spitz(Cachorro):
    def emitir_som(self):
        print(f"{self.nome} acabou de dizer: au,au,au,au,au,au!")

class Pitbull(Cachorro):
    def emitir_som(self):
        print(f"{self.nome} acabou de dizer: hulf hulf!")

class Gato(Animal):
    def emitir_som(self):
        print(f"{self.nome} acabou de dizer: Miau!")

class Galinha(Animal):
    def emitir_som(self):
        print(f"{self.nome} acabou de dizer: Cócócó!")


