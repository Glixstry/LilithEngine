"""
Lilith Engine v0.3
game.py

Main game loop.
"""

import pygame

from engine.engine import Engine
from engine.renderer import Renderer
from engine.debug import Debug

from scenes.game_scene import GameScene


class Game:

    def __init__(self):

        pygame.init()

        self.engine = Engine()

        self.engine.renderer = Renderer(self.engine)

        self.engine.debug = Debug(self.engine)

        self.scene = GameScene(self.engine)

        self.running = True

    def run(self):

        while self.running:

            self.engine.timer.tick()

            self.engine.input.update()

            for event in pygame.event.get():

                if event.type == pygame.QUIT:

                    self.running = False

            self.scene.update()

            self.engine.renderer.begin()

            self.scene.draw()

            self.engine.debug.draw()

            self.engine.renderer.end()

        pygame.quit()