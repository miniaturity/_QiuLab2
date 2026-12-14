from model import OthelloModel
from agent import MinimaxAgent

game = OthelloModel()
print("Initial Black valid moves:", game.get_valid_moves('B'))

ai = MinimaxAgent(player='B', depth=3)
best_move = ai.get_move(game)
print("AI chosen opening move:", best_move)

if best_move:
    game.make_move(best_move[0], best_move[1], 'B')
    print("Board after 1 move:")
    for row in game.grid:
        print(" ".join(str(cell) for cell in row))
else:
    print("Best move not found :(")

# Full headless game: AI vs AI
game = OthelloModel()
agents = {'B': MinimaxAgent('B', 3), 'W': MinimaxAgent('W', 2)}
while not game.is_terminal():
    p = game.current_player
    move = agents[p].get_move(game)
    if move is None:
        break
    game.make_move(move[0], move[1], p)
print("Final B/W:", game.count('B'), game.count('W'), "Winner:", game.winner())
