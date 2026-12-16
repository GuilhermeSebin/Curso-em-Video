#Conta Bancária
from hashlib import sha256
from getpass import getpass

class ContaBancaria:
    """Cria uma conta bancária e permite fazer saques e depósitos"""
    
    def __init__(self, id:int, titular:str = None, saldo:float = 0, chave:str = None):
        self._id = id #protegido (#)
        self._titular = titular #protegido (#)
        self.__saldo = saldo #privado (-)
        if chave is None:
            chave = self.pede_senha()
        self.__hash = sha256(chave.encode()).hexdigest()
        print(f"Conta criada com sucesso. Id número {self._id} com saldo R${self.__saldo:.2f}")
        
        
    def pede_senha(self) -> str:
        
        from pwinput import pwinput
        
        while True:
            senha = str(pwinput("Senha: ")).strip()
            if len(senha) >= 6:
                break
        
        return senha
    
    
    def validar_senha(self, chave):
        usuario = sha256(chave.encode()).hexdigest()
        if usuario == self.__hash:
            return True
        else:
            return False
        
        
    def __str__(self):
        #return f"A conta {self.id} de {self.titular} tem R${self.__saldo:.2f}"
        return f"Estado atual da conta: {self.__dict__}"
    
    
    def depositar(self, valor):
        valor = abs(valor)
        self.__saldo += valor
        print(f"Depósito de R${valor:.2f} autorizado na conta {self._id}.\n O total na conta é de R${self.__saldo:.2f}.")
        
    
    def sacar(self, valor:float, chave:str = None):
        valor = abs(valor)
        
        if chave == None:
            chave = self.pede_senha()
            
        if self.validar_senha(chave):
            if self.__saldo >= valor:
                self.__saldo -= valor
                print(f"Saque de R${valor:.2f} autorizado.\nSaldo restante: R${self.__saldo:.2f}.")
            else:
                print("Saque não autorizado. Saldo insuficiente.")
        else:
            print("Saque não autorizado.")
        
        
    @property
    def nome(self):
        return self._titular
    
    @nome.setter
    def nome(self, novonome:str = None):
        chave = self.pede_senha()
        
        if self.validar_senha(chave):
            if len(novonome) >= 5:
                self._titular = novonome
            else:
                print("Senha inválida. Não é possível alterar o nome do titular.")