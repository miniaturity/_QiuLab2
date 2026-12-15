import asyncio
import pygame
from model import OthelloModel
from agent import MinimaxAgent
from view import OthelloView
from controller import Controller, HumanPlayer

CELL = 80
PANEL = 60

args = {
    "black": "ai",
    "white": "ai",
    "depth": 3
}


def build_player(kind, color, depth):
    if kind == 'human':
        return HumanPlayer()
    return MinimaxAgent(player=color, depth=depth)


async def main():
    black = args['black']
    white = args['white']
    depth = args['depth']

    pygame.init()
    screen = pygame.display.set_mode((CELL * 8, CELL * 8 + PANEL), pygame.RESIZABLE)
    pygame.display.set_caption("Othello")

    players = {'B': build_player(black, 'B', depth), 'W': build_player(white, 'W', depth)}
    controller = Controller(OthelloModel(), OthelloView(screen, PANEL), players)
    controller = Controller(OthelloModel(), OthelloView(screen, PANEL), players)
    await controller.run()


if __name__ == '__main__':
    asyncio.run(main())