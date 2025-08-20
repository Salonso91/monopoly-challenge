

from app.models.property import Property
import random

'''
- self.size: define o tamanho fixo do tabuleiro (20 casas).
- _generate_properties(): cria 20 propriedades com valores aleatórios de venda e aluguel.
- get_property(position): retorna a propriedade na posição atual do jogador.
- reset_properties(): limpa os donos das propriedades (usado quando um jogador é eliminado).
- __repr__: imprime o estado atual do tabuleiro — útil pra debug ou logs.

'''


class Board:
    def __init__(self,  properties=None):
        self.size = 20
        # self.properties = self._generate_properties()
        self.properties = properties if properties else self._generate_properties()

    def _generate_properties(self):
        properties = []
        for i in range(self.size):
            sale_price = random.randint(100, 200)
            rent_value = random.randint(30, 100)
            properties.append(Property(position=i, sale_price=sale_price, rent_value=rent_value))
        return properties

    def get_property(self, position):
        return self.properties[position]

    def reset_properties(self):
        for prop in self.properties:
            prop.reset_owner()

    def __repr__(self):
        return "\n".join(str(p) for p in self.properties)