from modelos.cardapio.item_cardapio import itemCardapio
class Bebida(itemCardapio):
    def __init__(self,nome,preço,tamanho):
        super().__init__(nome,preço)
        self._tamanho = tamanho
    
    def __str__(self):
        return self._nome
    
    def aplicar_desconto(self):
        self._preço -= self._preço *0.05