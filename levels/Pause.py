import arcade

from levels.ui import MenuView, make_level


class Pause(MenuView):
    title = "Пауза"

    def __init__(self, game_view, level_number):
        super().__init__()
        self.game_view = game_view
        self.level_number = level_number

    def resume(self):
        self.window.show_view(self.game_view)

    def restart(self):
        self.window.show_view(make_level(self.level_number))

    def menu(self):
        from levels.MainMenu import MainMenu
        self.window.show_view(MainMenu())

    def fill(self, box):
        box.add(self.button("Продолжить", self.resume))
        box.add(self.button("Заново", self.restart))
        box.add(self.volume_row())
        box.add(self.button("В меню", self.menu))

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.resume()
