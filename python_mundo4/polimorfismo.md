# Polimorfismo
estado daquilo que se apresenta ou se comporta de várias formas diferentes.
"Um único nome, mas comportamentos diferentes."

O pato se locomove: anda, nada e voa. O método de locomoção tem o mesmo nome, mas a forma que ele atua é diferente.

## Python

### Function Overload
len("Guilherme") ---> 9 caracteres
len(["guilherme", "stela"]) ---> 2 itens na lista
len({"a":"x", "b":"y"}) ----> 2 itens no dicionário (chave:valor)

### Operador Overload
+ ---> pode calcular, concatenar ou adicionar valores a um contador
[3,5] + [2,4] ---> une os itens das listas (concatena, não soma)


### Inclusão (Override/Subtyping)                              -|
Quando um método sobrescreve um método da classe mãe.           |
                                                                | Utilizados pelo Python (Duck Typing)
### Sobrecarga (Overload)                                       |
Ad-Hoc Overloading ('Para este fim, para esta finalidade')     -|

### Coerção
Ad-Hoc Coercion

### Paramétrico
Template/Generic