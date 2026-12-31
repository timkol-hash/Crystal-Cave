from pathlib import Path

import arcade

from entities.Enemy import Enemy
from entities.Player import SPEED, Player
from levels.LevelOver import LevelOver
from levels.Pause import Pause
from levels.ui import make_level
from sound import sounds

ASSETS = Path(__file__).parent.parent / "assets"
SCALING = 1
GRAVITY = 1.6
JUMP = 30


class GreenMeadowFirst(arcade.View):
    def __init__(self):
        super().__init__()
        self.background = arcade.load_texture(ASSETS / "images" / "background1.png")
        self.tile_map = arcade.load_tilemap(ASSETS / "maps" / "level1.tmx", scaling=SCALING)
        self.scene = arcade.Scene.from_tilemap(self.tile_map)
        self.map_width = self.tile_map.width * self.tile_map.tile_width * SCALING
        self.player = Player(160, 200)
        self.player_list = arcade.SpriteList()
        self.player_list.append(self.player)
        sounds.play_music("levels.mp3")
        self.enemy_list = arcade.SpriteList()
        for obj in self.tile_map.object_lists["Enemies"]:
            start, end = [(x * SCALING, y * SCALING) for x, y in obj.shape]
            self.enemy_list.append(Enemy(start, end))

        self.physics = arcade.PhysicsEnginePlatformer(
            self.player, walls=self.scene["Platforms"], gravity_constant=GRAVITY)

        self.camera = arcade.Camera2D()
        self.score = 0
        self.score_text = arcade.Text("Кристаллы: 0", 16, 0, (40, 40, 60), 18)

    def on_show_view(self):
        self.player.change_x = 0

    def on_draw(self):
        self.clear()
        self.window.default_camera.use()
        arcade.draw_texture_rect(self.background, self.window.rect)
        self.camera.use()
        self.scene.draw()
        self.enemy_list.draw()
        self.player_list.draw()
        self.window.default_camera.use()
        self.score_text.y = self.window.height - 32
        self.score_text.draw()

    def on_update(self, delta_time):
        self.physics.update()
        self.player.left = max(0, self.player.left)
        self.player.right = min(self.map_width, self.player.right)
        self.player.animate(delta_time, self.physics.can_jump())
        self.enemy_list.update(delta_time)
        self.follow_player()

        for gem in arcade.check_for_collision_with_list(self.player, self.scene["Gems"]):
            gem.remove_from_sprite_lists()
            self.score += 1
            self.score_text.text = f"Кристаллы: {self.score}"
            sounds.play_sfx("sfx_gem.ogg")

        hit_hazard = arcade.check_for_collision_with_list(self.player, self.scene["Hazards"])
        hit_enemy = arcade.check_for_collision_with_list(self.player, self.enemy_list)
        if hit_hazard or hit_enemy or self.player.top < 0:
            sounds.play_sfx("sfx_hurt.ogg")
            self.window.show_view(make_level(1))
        elif arcade.check_for_collision_with_list(self.player, self.scene["Exit"]):
            self.window.show_view(LevelOver(1, gems=self.score))

    def follow_player(self):
        half_width = self.window.width / 2
        x = max(half_width, min(self.player.center_x, self.map_width - half_width))
        self.camera.position = (x, self.window.height / 2)

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.window.show_view(Pause(self, 1))
        elif key in (arcade.key.LEFT, arcade.key.A):
            self.player.change_x = -SPEED
        elif key in (arcade.key.RIGHT, arcade.key.D):
            self.player.change_x = SPEED
        elif key in (arcade.key.UP, arcade.key.W, arcade.key.SPACE) and self.physics.can_jump():
            self.physics.jump(JUMP)
            sounds.play_sfx("sfx_jump.ogg")
        elif key in (arcade.key.DOWN, arcade.key.S):
            self.player.change_y = -SPEED

    def on_key_release(self, key, modifiers):
        if key in (arcade.key.LEFT, arcade.key.A) and self.player.change_x < 0:
            self.player.change_x = 0
        elif key in (arcade.key.RIGHT, arcade.key.D) and self.player.change_x > 0:
            self.player.change_x = 0
        elif key in (arcade.key.UP, arcade.key.W, arcade.key.SPACE, arcade.key.DOWN, arcade.key.S):
            self.player.change_y = 0
