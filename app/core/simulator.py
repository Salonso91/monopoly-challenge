from app.models.game_board import Board
from app.models.property import Property
from app.models.player import ImpulsivePlayer, DemandingPlayer, CautiousPlayer, RandomPlayer
from app.core.game import Game

def create_players():
    return [
        ImpulsivePlayer("Impulsivo"),
        DemandingPlayer("Exigente"),
        CautiousPlayer("Cauteloso"),
        RandomPlayer("Aleatório")
    ]

def create_board():
    properties = []
    for i in range(20):
        rent = 10 + i * 2
        cost = 50 + i * 5
        properties.append(Property(f"Prop {i}", cost, rent))
    return Board(properties)

def run_simulation():
    players = create_players()
    board = create_board()
    game = Game(players, board)
    result = game.play()

    print(f"🏆 Vencedor: {result['winner']}")
    print("📊 Ranking final:")
    for i, name in enumerate(result["players"], start=1):
        print(f"{i}. {name}")

    return {
        "vencedor": result["winner"],
        "jogadores": result["players"]
    }


