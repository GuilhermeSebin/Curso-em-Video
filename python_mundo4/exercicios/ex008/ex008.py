#Conta Bancária

class ContaBancaria:
    """Cria uma conta bancária e permite fazer saques e depósitos"""
    
    def __init__(self, id, titular, saldo=0):
        self.id = id #publico (+) 
        self._titular = titular #protegido (#)
        self.__saldo = saldo #privado (-)
        print(f"Conta criada com sucesso. Id número {self.id} com saldo R${self.__saldo:.2f}")
        
    def __str__(self):
        #return f"A conta {self.id} de {self.titular} tem R${self.__saldo:.2f}"
        return f"Estado atual da conta: {self.__dict__}"
    
    def depositar(self, valor):
        valor = abs(valor)
        self.__saldo += valor
        print(f"Depósito de R${valor:.2f} autorizado.\n O total na conta é de R${self.__saldo:.2f}.")
    
    def sacar(self, valor):
        valor = abs(valor)
        if self.__saldo >= valor:
            self.__saldo -= valor
            print(f"Saque de R${valor:.2f} autorizado.\n Saldo restante: R${self.__saldo:.2f}.")
        else:
            print("Saque não autorizado. Saldo insuficiente.")
    