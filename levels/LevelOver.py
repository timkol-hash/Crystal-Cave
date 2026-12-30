from arcade.gui import UILabel

from levels.ui import DARK, LEVELS, MenuView, make_level


class LevelOver(MenuView):
    def __init__(self, level_number, gems=0):
        super().__init__()
        self.level_number = level_number
        self.gems = gems
        self.last = level_number == len(LEVELS)
        self.title = "Победа!" if self.last else "Уровень пройден!"

    def restart(self):
        self.window.show_view(make_level(self.level_number))

    def next_level(self):
        self.window.show_view(make_level(self.level_number + 1))

    def menu(self):
        from levels.MainMenu import MainMenu
        self.window.show_view(MainMenu())

    def fill(self, box):
        box.add(UILabel(text=f"Кристаллы: {self.gems}", font_size=18, text_color=DARK))
        if not self.last:
            box.add(self.button("Дальше", self.next_level))
        box.add(self.button("Заново", self.restart))
        box.add(self.volume_row())
        box.add(self.button("В меню", self.menu))
