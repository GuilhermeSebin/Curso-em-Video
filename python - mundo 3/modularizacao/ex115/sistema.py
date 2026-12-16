# sistema modularizado que permite cadastrar pessoas em texto simples com nome e idade. Funções de cadastrar e listar pessoas.
from time import sleep
from lib.interface import *
from lib.arquivo import *

arq = 'cursoemvideo.txt'

if not arquivoExiste(arq):
    criarArquivo(arq)

while True:
    resposta = menu(['Ver pessoas cadastradas', 'Cadastrar Pessoas', "Sair"])
    if resposta == 1:
        lerArquivo(arq)
    elif resposta == 2:
        cabecalho("Opção 2")
    elif resposta == 3:
        cabecalho("Saindo do sistema.")
        break
    else:
        print("Digite uma opção válida.")
    sleep(1)
        

