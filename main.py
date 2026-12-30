import arcade

from levels.MainMenu import MainMenu


def main():
    window = arcade.Window(1600, 1000, "Crystal Cave")
    window.show_view(MainMenu())
    arcade.run()


if __name__ == "__main__":
    main()