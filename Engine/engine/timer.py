"""
Lilith Engine v0.3
engine/timer.py

Handles all engine timing.
"""

import pygame

from settings import TARGET_FPS


class Timer:
    """Controls the engine timing."""

    def __init__(self) -> None:

        self.clock = pygame.time.Clock()

        # Time between frames (seconds)
        self.dt: float = 0.0

        # Frames Per Second
        self.fps: float = 0.0

        # Frame time in milliseconds
        self.frame_time: float = 0.0

        # Total frames rendered
        self.frame_count: int = 0

        # Total runtime in seconds
        self.elapsed_time: float = 0.0

    def tick(self) -> None:
        """
        Updates all timing values.
        Call once every frame.
        """

        self.dt = self.clock.tick(TARGET_FPS) / 1000.0

        self.frame_time = self.dt * 1000.0

        self.fps = self.clock.get_fps()

        self.frame_count += 1

        self.elapsed_time += self.dt