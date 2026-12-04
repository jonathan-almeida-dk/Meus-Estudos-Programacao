class Carteira:

    def __init__(self, valor:int|float = 0):
        self.__valor = valor

    def __str__(self):
        return f'Valor da carteira: R${self.__valor:.2f}'

    @property
    def saldo(self):
        return self.__saldo

    @saldo.setter
    def saldo(self, valor):
        raise PermissionError('Não é possível alterar o saldo diretamente. Use os métodos de depósito ou saque.')

    def __eq__(self, outro):
        if self.__saldo == outro.__saldo:
            return True
        else:
            return False

    def __iadd__(self, valor: int|float):
        self.__valor += valor
        return self