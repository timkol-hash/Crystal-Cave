import math
from pathlib import Path

import arcade

IMAGES = Path(__file__).parent.parent / "assets" / "images" / "enemies"


class Enemy(arcade.Sprite):
    def __init__(self, point_a, point_b, speed=80):
        self.frames = [arcade.load_texture(IMAGES / f"slime_{n}.png") for n in ("walk_a", "walk_b")]
        self.flipped = [frame.flip_left_right() for frame in self.frames]
        super().__init__(self.frames[0], scale=0.5)
        self.position = point_a
        self.start = point_a
        self.target = point_b
        self.speed = speed
        self.time = 0

    def update(self, delta_time: float = 1 / 60, *args, **kwargs):
        self.time += delta_time
        dx = self.target[0] - self.center_x
        dy = self.target[1] - self.center_y
        distance = math.hypot(dx, dy)
        step = self.speed * delta_time

        if distance <= step:
            self.position = self.target
            self.start, self.target = self.target, self.start
            return

        self.center_x += dx / distance * step
        self.center_y += dy / distance * step
        frames = self.flipped if dx > 0 else self.frames
        self.texture = frames[int(self.time * 6) % 2]
