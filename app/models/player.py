from abc import ABC, abstractmethod
import random

class player(ABC):
    def __init__(self, nome):
        self.name = nome
        self.balance = 300
        self.position = 0
        self.propriedades = []
        self.active = True

    # Todo jogador ira move-se a cada turno
    def move(self, passos, tamanho_tabuleiro):
        self.position = (self.position + passos) % tamanho_tabuleiro
        if self.position + passos >= tamanho_tabuleiro:
            self.balance += 100  # completou uma volta

    def paid(self, valor):
        self.balance -= valor
        if self.balance < 0:
            self.active = False
            self.propriedades.clear()

    def get_balance(self, valor):
        self.balance += valor

    def buy(self, propriedade):
        self.balance -= propriedade.sale_price
        self.propriedades.append(propriedade)
        propriedade.proprietario = self

    @abstractmethod
    def should_buy(self, propriedade):
        pass

    def __repr__(self):
        return f"{self.name} (Saldo: {self.balance})"

# Jogador impulsivo: compra sempre
class ImpulsivePlayer(player):
    def should_buy(self, propriedade):
        return self.balance >= propriedade.sale_price

# Jogador exigente: só compra se aluguel > 50
class DemandingPlayer(player):
    def should_buy(self, propriedade):
        return ( self.balance >= propriedade.sale_price and propriedade.rent_value > 50)

# Jogador cauteloso: só compra se sobrarem 80 após compra
class CautiousPlayer(player):
    def should_buy(self, propriedade):
        return self.balance - propriedade.sale_price >= 80

# Jogador aleatório: 50% de chance de comprar
class RandomPlayer(player):
    def should_buy(self, propriedade):
        return (
            self.balance >= propriedade.sale_price and
            random.choice([True, False])
        )