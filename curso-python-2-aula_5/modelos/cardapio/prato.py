from modelos.cardapio.item_cardapio import itemCardapio 
class Prato(itemCardapio):
    def __init__(self,nome,preço,descriçao):
        super().__init__(nome,preço)# o super permite que acesse informaçoes de outra classe. Como nome e preço está em todas, se usa assim que é melhor
        self._descriçao = descriçao # pega a descrição que so tem na classe prato e adiciona a descrição que eu desejar 
    
    def __str__(self):# cria uma def que é so de leitura
        return self._nome
    
    def aplicar_desconto(self):
        self._preço -= self._preço *0.08