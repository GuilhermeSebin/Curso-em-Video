def notas(*notas, sit=False):
    """Analisar notas e avaliações de alunos.
    
    Args:
        notas: notas dos alunos da turma.
        sit: situação geral baseado na média da turma (opcional)

    Returns:
        dicionário com a total, máximo, mínimo e média das notas fornecidas.
    """
  
    r = dict()
    r['Total'] = len(notas)
    r['Maior'] = max(notas)
    r['Menor'] = min(notas)
    r['Média'] = sum(notas)/len(notas)
    if sit:
        if r['Média'] >= 7:
            r['Situação'] = 'Boa'
        elif r['Média'] >= 5:
            r['Situação'] = 'Razoável'
        else:
            r['Situação'] = 'Ruim'
    return r
    
    
    
    
    
resp = notas(5.5, 2.2, 9.1, 8.5, sit=True)
print(resp)
help(notas)
