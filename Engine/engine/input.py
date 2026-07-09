"""
Lilith Engine v0.3
engine/input.py

Handles all keyboard input.
"""

import pygame


class Input:
    """Handles keyboard input."""

    def __init__(self) -> None:
        self.keys = pygame.key.get_pressed()

    def update(self) -> None:
        """
        Update keyboard state.
        Call once every frame.
        """
        self.keys = pygame.key.get_pressed()

    def is_key_pressed(self, key: int) -> bool:
        """
        Returns True if the specified key is currently pressed.
        """
        return self.keys[key]