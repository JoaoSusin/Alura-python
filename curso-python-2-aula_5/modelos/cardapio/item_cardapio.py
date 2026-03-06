from abc import ABC, abstractmethod # faz com que, toda classe que herda o itemcardapio, usando o @abstractmethod para criar uma def, herda essa def junto com a classe 
class itemCardapio(ABC):
    def __init__(self,nome,preço):
        self._nome = nome
        self._preço = preço
    
    @abstractmethod
    def aplicar_desconto(self):
        pass