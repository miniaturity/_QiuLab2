import pygame
from model import N, EMPTY

BG = (20, 110, 60)
LINE = (10, 70, 35)
BLACK = (15, 15, 15)
WHITE = (240, 240, 240)
HINT = (255, 255, 255, 90)
PANEL = (30, 30, 30)
TEXT = (235, 235, 235)


class OthelloView:
    def __init__(self, screen, panel_height=60):
        self.screen = screen
        self.panel_height = panel_height
        self.font = pygame.font.SysFont(None, 30)

    @property
    def cell(self):
        w, h = self.screen.get_size()
        return min(w, h - self.panel_height) // N

    def pixel_to_cell(self, x, y):
        c, r = x // self.cell, y // self.cell
        return (r, c) if 0 <= r < N and 0 <= c < N else None

    def cell_center(self, r, c):
        s = self.cell
        return c * s + s // 2, r * s + s // 2

    def draw(self, model, status, show_hints=True):
        s = self.cell
        self.screen.fill(PANEL)
        pygame.draw.rect(self.screen, BG, (0, 0, s * N, s * N))
        for i in range(N + 1):
            pygame.draw.line(self.screen, LINE, (i * s, 0), (i * s, s * N), 2)
            pygame.draw.line(self.screen, LINE, (0, i * s), (s * N, i * s), 2)

        for r in range(N):
            for c in range(N):
                piece = model.grid[r][c]
                if piece != EMPTY:
                    color = BLACK if piece == 'B' else WHITE
                    pygame.draw.circle(self.screen, color, self.cell_center(r, c), int(s * 0.4))

        if show_hints and not model.is_terminal():
            overlay = pygame.Surface((s, s), pygame.SRCALPHA)
            pygame.draw.circle(overlay, HINT, (s // 2, s // 2), s // 8)
            for r, c in model.get_valid_moves(model.current_player):
                self.screen.blit(overlay, (c * s, r * s))

        label = self.font.render(status, True, TEXT)
        self.screen.blit(label, (10, s * N + (self.panel_height - label.get_height()) // 2))
        pygame.display.flip()
