from model import other


class MinimaxAgent:
    def __init__(self, player='B', depth=3):
        self.player = player
        self.opponent = other(player)
        self.depth = depth

    def evaluate(self, state):
        return state.count(self.player) - state.count(self.opponent)

    def get_move(self, state):
        _, move = self.minimax(state.clone(), self.depth, True)
        return move

    def minimax(self, state, depth, maximizing_player):
        if depth == 0 or state.is_terminal():
            return self.evaluate(state), None

        current_player = self.player if maximizing_player else self.opponent
        valid_moves = state.get_valid_moves(current_player)

        if not valid_moves:
            score, _ = self.minimax(state, depth - 1, not maximizing_player)
            return score, None

        best_move = None
        best_score = float('-inf') if maximizing_player else float('inf')
        for move in valid_moves:
            sim_state = state.clone()
            sim_state.make_move(move[0], move[1], current_player)
            # make_move may auto-skip a player, so sync with the model's turn
            next_max = sim_state.current_player == self.player
            score, _ = self.minimax(sim_state, depth - 1, next_max)
            if (maximizing_player and score > best_score) or \
               (not maximizing_player and score < best_score):
                best_score = score
                best_move = move
        return best_score, best_move
