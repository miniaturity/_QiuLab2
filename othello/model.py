N = 8
EMPTY = '.'
DIRECTIONS = [
    (-1, -1), (-1, 0), (-1, 1),
    ( 0, -1), ( 0, 1),
    ( 1, -1), ( 1, 0), ( 1, 1),
]


def other(player):
    return 'W' if player == 'B' else 'B'


class OthelloModel:
    def __init__(self):
        self.grid = [[EMPTY] * N for _ in range(N)]
        self.grid[3][3] = self.grid[4][4] = 'W'
        self.grid[3][4] = self.grid[4][3] = 'B'
        self.current_player = 'B'

    def clone(self):
        new_model = OthelloModel()
        new_model.grid = [row[:] for row in self.grid]
        new_model.current_player = self.current_player
        return new_model

    def _in_bounds(self, r, c):
        return 0 <= r < N and 0 <= c < N

    def _get_flips_in_direction(self, r, c, dr, dc, player):
        flips = []
        curr_r, curr_c = r + dr, c + dc
        opponent = other(player)

        while self._in_bounds(curr_r, curr_c):
            cell = self.grid[curr_r][curr_c]
            if cell == opponent:
                flips.append((curr_r, curr_c))
                curr_r += dr
                curr_c += dc
            elif cell == player:
                return flips
            else:
                return []
        return []

    def get_flips(self, r, c, player):
        if not self._in_bounds(r, c) or self.grid[r][c] != EMPTY:
            return []
        flips = []
        for dr, dc in DIRECTIONS:
            flips.extend(self._get_flips_in_direction(r, c, dr, dc, player))
        return flips

    def get_valid_moves(self, player):
        return [(r, c) for r in range(N) for c in range(N)
                if self.get_flips(r, c, player)]

    def make_move(self, r, c, player):
        flips = self.get_flips(r, c, player)
        if not flips:
            return False
        self.grid[r][c] = player
        for fr, fc in flips:
            self.grid[fr][fc] = player

        opponent = other(player)
        self.current_player = opponent
        if not self.get_valid_moves(opponent):
            self.current_player = player
        return True

    def is_terminal(self):
        return not self.get_valid_moves('B') and not self.get_valid_moves('W')

    def count(self, player):
        return sum(row.count(player) for row in self.grid)

    def winner(self):
        b, w = self.count('B'), self.count('W')
        return 'B' if b > w else 'W' if w > b else None
