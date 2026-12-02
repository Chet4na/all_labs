"""
GameEngine: owns the targets and handles player clicks.

Handles:
- Moving targets
- Hit/miss detection
- Score and combo
- 30-second timed rounds
"""

import random
import time

from game.target import Target
from game.hit_detection import check_hit
from game.renderer import WIDTH, HEIGHT

NUM_TARGETS = 3
TARGET_RADIUS = 28
ROUND_DURATION = 30


class GameEngine:
    def __init__(self):
        self.start_new_round()

    def _random_target(self):
        x = random.randint(
            TARGET_RADIUS + 10,
            WIDTH - TARGET_RADIUS - 10
        )

        y = random.randint(
            TARGET_RADIUS + 10,
            HEIGHT - TARGET_RADIUS - 10
        )

        return Target(
            x,
            y,
            radius=TARGET_RADIUS
        )

    def start_new_round(self):
        """Start a fresh 30-second round."""

        self.targets = [
            self._random_target()
            for _ in range(NUM_TARGETS)
        ]

        self.hits = 0
        self.misses = 0
        self.score = 0
        self.combo = 0

        # Start the timer
        self.start_time = time.time()

        self.game_over = False

    def get_remaining_time(self):
        """Return the number of seconds remaining."""

        elapsed = time.time() - self.start_time
        remaining = ROUND_DURATION - elapsed

        return max(0, remaining)

    def handle_click(self, pos):
        """Process a mouse click."""

        # Don't accept clicks after the round ends
        if self.game_over:
            return

        target = check_hit(self.targets, pos)

        if target is not None:
            # Hit
            self.hits += 1
            self.combo += 1

            # More consecutive hits = more points
            self.score += 10 * self.combo

            # Replace the hit target
            self.targets.remove(target)
            self.targets.append(self._random_target())

        else:
            # Miss
            self.misses += 1
            self.combo = 0

    def update(self):
        """Update the game every frame."""

        # Don't update after the round is over
        if self.game_over:
            return

        # Check whether the timer has expired
        if self.get_remaining_time() <= 0:
            self.game_over = True
            return

        # Move the targets
        for target in self.targets:
            target.update(WIDTH, HEIGHT)

    def draw(self, surface, font):
        from game import renderer

        renderer.draw_scene(surface, self.targets)

        # Calculate remaining time
        remaining = self.get_remaining_time()

        # Display whole seconds
        time_left = int(remaining + 0.999)

        renderer.draw_text(
            surface,
            font,
            f"Score: {self.score}",
            (10, 10)
        )

        renderer.draw_text(
            surface,
            font,
            f"Combo: x{self.combo}",
            (10, 40)
        )

        renderer.draw_text(
            surface,
            font,
            f"Hits: {self.hits}  Misses: {self.misses}",
            (10, 70)
        )

        renderer.draw_text(
            surface,
            font,
            f"Time: {time_left}",
            (WIDTH - 130, 10)
        )

        # Show final screen when time runs out
        if self.game_over:
            renderer.draw_banner(
                surface,
                font,
                f"ROUND OVER! Score: {self.score} | Press R to restart"
            )