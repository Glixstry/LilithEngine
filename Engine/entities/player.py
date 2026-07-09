"""
Lilith Engine v0.3
entities/player.py
"""

import pygame

from entities.entity import Entity

from settings import (
    PLAYER_RADIUS,
    PLAYER_SPEED,
    RED,
    WIDTH,
    HEIGHT,
)


class Player(Entity):

    def __init__(self, engine):

        super().__init__(engine)

        self.radius = PLAYER_RADIUS

        self.speed = PLAYER_SPEED

        self.rect = pygame.Rect(
            0,
            0,
            self.radius * 2,
            self.radius * 2,
        )

        self.rect.center = (WIDTH // 2, HEIGHT // 2)

        self.x = float(self.rect.centerx)
        self.y = float(self.rect.centery)

        self.screen_rect = pygame.Rect(
            0,
            0,
            WIDTH,
            HEIGHT,
        )

    def update(self):

        dt = self.engine.timer.dt

        input = self.engine.input

        if input.is_key_pressed(pygame.K_a):
            self.x -= self.speed * dt

        if input.is_key_pressed(pygame.K_d):
            self.x += self.speed * dt

        if input.is_key_pressed(pygame.K_w):
            self.y -= self.speed * dt

        if input.is_key_pressed(pygame.K_s):
            self.y += self.speed * dt

        self.rect.center = (int(self.x), int(self.y))

        self.rect.clamp_ip(self.screen_rect)

        self.x = self.rect.centerx
        self.y = self.rect.centery

    def draw(self):

        self.engine.renderer.draw_circle(
            RED,
            self.rect.center,
            self.radius,
        )