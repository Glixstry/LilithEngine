"""
Lilith Engine v0.3
engine/engine.py

Central engine class.
Owns every engine subsystem.
"""

from engine.window import Window
from engine.timer import Timer
from engine.input import Input


class Engine:
    """Central engine object."""

    def __init__(self) -> None:

        self.window = Window()

        self.timer = Timer()

        self.input = Input()

        # Will be initialized later
        self.renderer = None
        self.debug = None