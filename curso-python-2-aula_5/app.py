from modelos.restaurante import Restaurante
from modelos.cardapio.bebida import Bebida
from modelos.cardapio.prato import Prato

restaurante_praca = Restaurante('praça', 'Gourmet')
bebida_suco = Bebida('Suco de melancia', 5.00, 'Grande')
bebida_suco.aplicar_desconto()
prato_paozinho = Prato('Paozinho',2.00,'O melhor pão da cidade')
prato_paozinho.aplicar_desconto()
restaurante_praca.adiconar_no_cardápio(bebida_suco)
restaurante_praca.adiconar_no_cardápio(prato_paozinho)



def main():
    restaurante_praca.exibir_cardapio
        

if __name__ == '__main__':
    main()