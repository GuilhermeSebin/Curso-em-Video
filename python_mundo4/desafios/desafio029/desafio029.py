from rich import print

class Diario:
    def __init__(self, senhamestra="Tomo"):
        self.__segredos = []
        self.__senha = senhamestra.strip()
    
    
    def escrever(self, mensagem):
        if isinstance(mensagem, str) and len(mensagem) > 0:
            self.__segredos.append(mensagem.strip())
    
    
    def ler(self, senha = None):
        if senha != self.__senha:
            raise PermissionError("[red]Senha inválida. Você não pode ler meu diário![/]")
        else:
            print(f"[pink]Diário aberto![/]")
            for segredo in self.__segredos:
                print(f"[cyan]- {segredo}[/]")
    
    
    @property
    def senha(self):
        raise PermissionError(f"Você não tem a senha correta.")