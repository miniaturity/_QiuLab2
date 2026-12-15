import pygame
import asyncio

class HumanPlayer:
    is_human = True


class Controller:
    def __init__(self, model, view, players, ai_delay_ms=400):
        self.model = model
        self.view = view
        self.players = players
        self.ai_delay_ms = ai_delay_ms
        self.clock = pygame.time.Clock()

    def status(self):
        m = self.model
        score = f"B {m.count('B')} - W {m.count('W')}"
        if m.is_terminal():
            w = m.winner()
            result = "Draw" if w is None else f"{'Black' if w == 'B' else 'White'} wins"
            return f"Game over: {result}  ({score})  R: restart"
        name = 'Black' if m.current_player == 'B' else 'White'
        return f"{name} to move  ({score})"

    def restart(self):
        fresh = type(self.model)()
        self.model.grid = fresh.grid
        self.model.current_player = fresh.current_player

    def human_click(self, pos):
        cell = self.view.pixel_to_cell(*pos)
        if cell:
            self.model.make_move(cell[0], cell[1], self.model.current_player)

    def ai_turn(self, agent):
        move = agent.get_move(self.model)
        if move:
            self.model.make_move(move[0], move[1], self.model.current_player)

    async def run(self):
        running = True
        while running:
            player = self.players[self.model.current_player]
            human_turn = getattr(player, 'is_human', False)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    self.restart()
                    self.ai_ready_at = None
                elif (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1
                      and human_turn and not self.model.is_terminal()):
                    self.human_click(event.pos)

            self.view.draw(self.model, self.status(), show_hints=human_turn)

            if not human_turn and not self.model.is_terminal():
                now = pygame.time.get_ticks()
                if self.ai_ready_at is None:
                    self.ai_ready_at = now + self.ai_delay_ms
                elif now >= self.ai_ready_at:
                    self.ai_turn(player)
                    self.ai_ready_at = None
            else:
                self.ai_ready_at = None

            self.clock.tick(60)
            await asyncio.sleep(0)   # yield to the browser every frame
        pygame.quit()
