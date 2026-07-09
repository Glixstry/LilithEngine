"""
Lilith Engine v0.3
engine/window.py

Creates and manages the game window.
"""

import pygame

from settings import (
    WIDTH,
    HEIGHT,
    TITLE,
    BACKGROUND_COLOR,
)


class Window:
    """Handles the game window."""

    def __init__(self) -> None:

        self.surface = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption(TITLE)

    def clear(self) -> None:
        """Clear the screen."""

        self.surface.fill(BACKGROUND_COLOR)

    def update(self) -> None:
        """Update the display."""

        pygame.display.flip()

    def get_surface(self) -> pygame.Surface:
        """Return the display surface."""

        return self.surface