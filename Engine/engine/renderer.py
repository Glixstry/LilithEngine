"""
Lilith Engine v0.3
engine/renderer.py

Handles all rendering.
"""

import pygame


class Renderer:
    """Draws objects to the screen."""

    def __init__(self, engine) -> None:

        self.engine = engine

        self.surface = engine.window.get_surface()

        self.draw_calls = 0

    def begin(self) -> None:
        """Prepare a new frame."""

        self.draw_calls = 0

        self.engine.window.clear()

    def draw_circle(
        self,
        color: tuple[int, int, int],
        center: tuple[int, int],
        radius: int,
    ) -> None:

        pygame.draw.circle(
            self.surface,
            color,
            center,
            radius,
        )

        self.draw_calls += 1

    def draw_text(
        self,
        surface: pygame.Surface,
        position: tuple[int, int],
    ) -> None:

        self.surface.blit(surface, position)

        self.draw_calls += 1

    def end(self) -> None:
        """Finish rendering."""

        self.engine.window.update()