"""
Lilith Engine v0.3
scenes/game_scene.py

Main gameplay scene.
"""

from scenes.scene import Scene
from entities.player import Player


class GameScene(Scene):
    """Main game scene."""

    def __init__(self, engine):

        super().__init__(engine)

        self.entities = []

        self.player = Player(engine)

        self.entities.append(self.player)

    def update(self):

        for entity in self.entities:
            entity.update()

    def draw(self):

        for entity in self.entities:
            entity.draw()