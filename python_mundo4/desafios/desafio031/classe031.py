class Retangulo:
    
    def __init__(self, base =1, altura=1):
        self._base = None
        self._altura = None
        self._area = None
        
        self.base = base
        self.altura = altura
        
        
    @property
    def base(self):
        return self._base
    
    @base.setter
    def base(self, valor):
        if isinstance(valor, float) and not isinstance(valor,int):
            raise TypeError("Valor deve ser um número.")
        if valor < 0:
            ValueError("Valor inválido.")
        else:
            self._base = valor
    
    @property
    def altura(self):
        return self._altura
    
    @altura.setter
    def altura(self, valor):
        if isinstance(valor, float) and not isinstance(valor,int):
            raise TypeError("Valor deve ser um número.")
        if valor < 0:
            ValueError("Valor inválido.")
        else:
            self._altura = valor
        
        
    @property
    def area(self):
        self._area = self._base * self._altura
        return self._area
    
    @area.setter
    def area(self):
        raise PermissionError("Área não pode ser configurada.")
    
    
    @property
    def medidas(self):
        return f'Base = {self.base} \nAltura = {self.altura}'
    
    @medidas.setter
    def medidas(self, valores:tuple):
        if not isinstance(valores, tuple):
            raise TypeError("As medidas devem ser informadas em uma tupla")
        if len(valores) != 2:
            raise SyntaxError("Informe uma tupla com dois valores numéricos")
        if isinstance(valores[0], float) or isinstance(valores[0], int):
            self.base = valores[0]
        else:
            raise TypeError("Base deve ser um número")
        if isinstance(valores[1], float) or isinstance(valores[1], int):
            self.altura = valores[1]
        else:
            raise TypeError("Altura deve ser um número")    