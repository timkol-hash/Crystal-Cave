import math

import arcade


class Enemy(arcade.Sprite):
    def __init__(self, point_a, point_b, speed=100):
        super().__init__(":resources:images/enemies/slimeBlue.png", scale=0.5)
        self.position = point_a
        self.start = point_a
        self.target = point_b
        self.speed = speed
        self.left_texture = self.texture
        self.right_texture = self.texture.flip_left_right()

    def update(self, delta_time: float = 1 / 60, *args, **kwargs):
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

        if dx > 0:
            self.texture = self.right_texture
        elif dx < 0:
            self.texture = self.left_texture
