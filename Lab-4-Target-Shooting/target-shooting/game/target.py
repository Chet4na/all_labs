"""
Target: a circular target the player clicks on.

(x, y) is the CENTER of the circle.
"""

import random
import pygame


class Target:
    def __init__(self, x, y, radius=28, color=(230, 90, 70)):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color

        # Give every target its own movement speed and direction
        self.vx = random.choice([-1, 1]) * random.uniform(1.5, 3.0)
        self.vy = random.choice([-1, 1]) * random.uniform(1.0, 2.5)

    def get_bounding_rect(self):
        """Returns the square bounding box around the circle."""
        return pygame.Rect(
            int(self.x - self.radius),
            int(self.y - self.radius),
            self.radius * 2,
            self.radius * 2
        )

    def update(self, width, height):
        """Move the target and bounce off the edges."""

        self.x += self.vx
        self.y += self.vy

        # Bounce off left/right edges
        if self.x - self.radius <= 0:
            self.x = self.radius
            self.vx *= -1

        elif self.x + self.radius >= width:
            self.x = width - self.radius
            self.vx *= -1

        # Bounce off top/bottom edges
        if self.y - self.radius <= 0:
            self.y = self.radius
            self.vy *= -1

        elif self.y + self.radius >= height:
            self.y = height - self.radius
            self.vy *= -1