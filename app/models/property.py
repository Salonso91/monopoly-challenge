
'''
Essa classe irá representar o tabuleiro

- position: a posição da propriedade no tabuleiro (0 a 19).
- sale_price: quanto custa para comprar.
- rent_value: quanto custa o aluguel.
- owner: referência ao jogador que comprou a propriedade.
- is_available(): verifica se a propriedade está livre.
- reset_owner(): limpa o dono (usado quando o jogador é eliminado).
- __repr__: facilita o debug imprimindo o estado da propriedade.


'''

class Property:
    def __init__(self, position: int, sale_price: int, rent_value: int):
        self.position = position
        self.sale_price = sale_price
        self.rent_value = rent_value
        self.owner = None  # Will be set to a Player instance

    def is_available(self):
        return self.owner is None

    def reset_owner(self):
        self.owner = None

    def __repr__(self):
        owner_name = self.owner.name if self.owner else "None"
        return (
            f"Property(pos={self.position}, price={self.sale_price}, "
            f"rent={self.rent_value}, owner={owner_name})"
        )