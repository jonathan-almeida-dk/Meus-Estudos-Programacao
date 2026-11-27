class Mae:
    def __init__(self, nome:str = 'Mamãe'):
        self.nome = nome

    def fazer_pudim(self):
        print(f'{self.nome} está fazendo um pudim de leite condensado.')

    def fritar_coxinha(self):
        print(f'{self.nome} está fritando uma coxinha de frango.')

class Filha(Mae):
    def fazer_pudim(self):
        print(f'{self.nome} está fazendo um pudim de chocolate.')

class Filho(Mae):
    def fritar_coxinha(self):
        print(f'{self.nome} está fritando uma coxinha de queijo.')