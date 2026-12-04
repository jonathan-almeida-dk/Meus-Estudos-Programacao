from functools import singledispatchmethod

class Analisador:

    @singledispatchmethod
    def analisar(self, valor):
        print(f'Analisando o valor {valor} de tipo desconhecido.')

    @analisar.register
    def _(self, valor: int):
        print(f'Analisando o valor {valor} como inteiro.')

    @analisar.register
    def _(self, valor: float):
        print(f'Analisando o valor {valor} como float.')

    @analisar.register
    def _(self, valor: str):
        print(f'Analisando o valor {valor} como string.')
        
    @analisar.register
    def _(self, valor: tuple|list|dict):
        print(f'Analisando o valor {valor} como sequência.')

    
