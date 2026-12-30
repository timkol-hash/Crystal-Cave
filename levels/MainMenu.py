import arcade

from levels.ui import MenuView, make_level
from sound import sounds


class MainMenu(MenuView):
    title = "Crystal Cave"

    def on_show_view(self):
        super().on_show_view()
        sounds.play_music("menu.mp3")

    def fill(self, box):
        box.add(self.button("Играть", lambda: self.window.show_view(make_level(1))))
        box.add(self.volume_row())
        box.add(self.button("Выход", arcade.exit))
