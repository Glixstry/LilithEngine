"""
Lilith Engine v0.3
entities/entity.py

Base entity class.
"""


class Entity:
    """Base class for all game objects."""

    def __init__(self, engine) -> None:

        self.engine = engine

    def update(self) -> None:
        """Update the entity."""
        pass

    def draw(self) -> None:
        """Draw the entity."""
        pass