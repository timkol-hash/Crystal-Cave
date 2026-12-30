import importlib
from pathlib import Path

import arcade
from arcade.gui import (NinePatchTexture, UIAnchorLayout, UIBoxLayout, UILabel,
                        UIManager, UITextureButton)

from sound import sounds

IMAGES = Path(__file__).parent.parent / "assets" / "images" / "ui"
DARK = (60, 40, 30, 255)
LEVELS = ["GreenMeadowFirst", "DarkCaveSecond", "CrystalCaveThird"]


def patch(name, left=20, right=20, bottom=20, top=20):
    texture = arcade.load_texture(IMAGES / f"{name}.png")
    return NinePatchTexture(left, right, bottom, top, texture)


def make_level(number):
    name = LEVELS[number - 1]
    module = importlib.import_module(f"levels.{name}")
    return getattr(module, name)()


class MenuView(arcade.View):
    title = ""
    background = (40, 36, 52)

    def __init__(self):
        super().__init__()
        self.manager = UIManager()

    def on_show_view(self):
        self.build()
        self.manager.enable()

    def on_hide_view(self):
        self.manager.disable()

    def build(self):
        self.manager.clear()
        box = UIBoxLayout(space_between=10)
        banner = UITextureButton(width=420, height=64, text=self.title,
                                 texture=patch("banner", 40, 40, 16, 16),
                                 style=self.style((255, 255, 255, 255), 22))
        box.add(banner)
        self.fill(box)
        box.with_padding(all=24)
        box.with_background(texture=patch("panel"))
        anchor = UIAnchorLayout()
        anchor.add(box)
        self.manager.add(anchor)

    def fill(self, box):
        pass

    def style(self, color=DARK, size=16):
        normal = UITextureButton.UIStyle(font_size=size, font_color=color)
        return {"normal": normal, "hover": normal, "press": normal, "disabled": normal}

    def button(self, text, action, width=280, height=48):
        button = UITextureButton(width=width, height=height, text=text,
                                 texture=patch("button"),
                                 texture_hovered=patch("button_hover"),
                                 texture_pressed=patch("button_pressed"),
                                 style=self.style())

        @button.event("on_click")
        def on_click(event):
            sounds.play_sfx("click.wav")
            action()

        return button

    def volume_row(self, title, key):
        row = UIBoxLayout(vertical=False, space_between=10)
        label = UILabel(text="", width=200, align="center", font_size=14, text_color=DARK)

        def refresh():
            label.text = f"{title}: {round(sounds.volumes[key] * 100)}%"

        def change(delta):
            sounds.change(key, delta)
            refresh()

        refresh()
        row.add(self.button("-", lambda: change(-0.1), 48))
        row.add(label)
        row.add(self.button("+", lambda: change(0.1), 48))
        return row

    def add_volume(self, box):
        box.add(self.volume_row("Музыка", "music"))
        box.add(self.volume_row("Звуки", "sfx"))

    def on_draw(self):
        self.clear(color=self.background)
        self.manager.draw()
