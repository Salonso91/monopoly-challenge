import random


class Game:
    def __init__(self, players, board):
        self.players = players
        self.board = board
        self.rounds = 0
        self.max_rounds = 1000
        self.turn_order = random.sample(players, len(players))

    def play(self):
        while self.rounds < self.max_rounds and self._active_players_count() > 1:
            # print(f'Começou o turno {self.rounds +1}')
            for player in self.turn_order:
                if player.active:
                    self._play_turn(player)
            self.rounds += 1

        return self._get_results()

    def _play_turn(self, player):
        steps = random.randint(1, 6)

        # print(f'Jogador {player} jogou o dado - resultado {steps}')

        player.move(steps, self.board.size)
        current_property = self.board.get_property(player.position)
        
        # print(f'Jogador {player} jogou o está na propriedade {player.position}')

        if current_property.is_available():
            # print(f'Jogador {player} propriedade {current_property.position} está disponivel para compra')
            if player.should_buy(current_property):
                # print(f'Jogador {player} decidiu comprar a propriedade')
                player.buy(current_property)
        elif current_property.owner and current_property.owner != player:
            # print(f'Jogador {player} propriedade pertence ao {current_property.owner}')
            player.pay(current_property.rent_value)
            current_property.owner.receive(current_property.rent_value)
            # print(f'{current_property.owner} recebe {current_property.rent_value} do Jogador {player}')

        if not player.active:
            for prop in player.properties:
                prop.reset_owner()
            player.properties.clear()

    def _active_players_count(self):
        return sum(1 for p in self.players if p.active)

    def _get_results(self):
        sorted_players = sorted(self.players, key=lambda p: p.balance, reverse=True)
        winner = sorted_players[0].name
        ranking = [p.name for p in sorted_players]
        return {
            "winner": winner,
            "players": ranking
        }