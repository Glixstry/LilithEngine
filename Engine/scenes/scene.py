"""
Lilith Engine v0.3
scenes/scene.py
"""


class Scene:
    """Base scene."""

    def __init__(self, engine):

        self.engine = engine

    def update(self):
        pass

    def draw(self):
        pass