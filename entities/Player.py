from pathlib import Path

import arcade

IMAGES = Path(__file__).parent.parent / "assets" / "images" / "player"
SPEED = 10


class Player(arcade.Sprite):
    def __init__(self, x, y):
        self.frames = {n: arcade.load_texture(IMAGES / f"{n}.png")
                       for n in ("idle", "jump", "walk_a", "walk_b")}
        self.flipped = {n: t.flip_left_right() for n, t in self.frames.items()}
        super().__init__(self.frames["idle"], scale=0.7)
        self.position = (x, y)
        self.facing_left = False
        self.time = 0

    def animate(self, delta_time, on_ground):
        self.time += delta_time
        if self.change_x:
            self.facing_left = self.change_x < 0
        if not on_ground:
            name = "jump"
        elif self.change_x:
            name = ("walk_a", "walk_b")[int(self.time * 8) % 2]
        else:
            name = "idle"
        frames = self.flipped if self.facing_left else self.frames
        self.texture = frames[name]
