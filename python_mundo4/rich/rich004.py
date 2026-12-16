from rich import print
from rich import inspect

class ContaBancaria():
    """Cria uma conta bancária e permite fazer saques e depósitos"""
    
    def __init__(self, id, titular, saldo=0):
        self.id = id
        self.titular = titular
        self.saldo = saldo
        print(f"Conta criada com sucesso. Id número {self.id} com saldo R$ {self.saldo:.2f}")
        
    def __str__(self):
        return f"A conta {self.id} de {self.titular} tem R$ {self.saldo:.2f}"
    
    def depositar(self, valor):
        self.saldo += valor
        print(f"Depósito de R$ {valor:.2f} autorizado.\n O total na conta é de R$ {self.saldo:.2f}.")
    
    def sacar(self, valor):
        if self.saldo >= valor:
            self.saldo -= valor
            print(f"Saque de R$ {valor:.2f} autorizado.\n Saldo restante: R$ {self.saldo:.2f}.")
        else:
            print(f"Saque não permitido. Saldo insuficiente.")
            
            
c = ContaBancaria(111, "José", 1000)

inspect(c)