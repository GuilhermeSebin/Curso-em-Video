# def titulo(txt):
#     print('-' * 30)
#     print(txt)
#     print('-' * 30)
    
# titulo("Hello fucker")
# titulo("tem viagem programada")
########################################
# def soma(a,b):
#     print(a + b)
    
# soma(4,8)
########################################
# def contador(*num):
#     print(num)
#     tam = print(f"Quantia de elementos: {len(num)}")
#     print(f"Soma dos elementos: {sum(num)}")
        
    
# contador(2,1,7)
# contador(10,5,8,7,10)
#########################################
valores = [5, 7, 10, 85, 2]

def dobra(lst):
    pos = 0
    while pos < len(lst):
        lst[pos] *= 2
        pos += 1
dobra(valores)
print(valores)