"""
Lilith Engine v0.3
engine/debug.py

Draws the debug overlay.
"""

import os

import pygame
import psutil

from settings import FONT_NAME, FONT_SIZE, WHITE


class Debug:
    """Displays engine debug information."""

    def __init__(self, engine) -> None:

        self.engine = engine

        self.font = pygame.font.SysFont(FONT_NAME, FONT_SIZE)

        self.process = psutil.Process(os.getpid())

    def draw(self) -> None:

        fps = self.engine.timer.fps

        frame_time = self.engine.timer.frame_time

        ram = self.process.memory_info().rss / (1024 * 1024)

        draw_calls = self.engine.renderer.draw_calls

        debug_lines = [
            f"FPS        : {fps:.1f}",
            f"Frame Time : {frame_time:.2f} ms",
            f"RAM        : {ram:.2f} MB",
            f"Draw Calls : {draw_calls}",
        ]

        y = 10

        for line in debug_lines:

            text = self.font.render(line, True, WHITE)

            self.engine.renderer.draw_text(text, (10, y))

            y += 22