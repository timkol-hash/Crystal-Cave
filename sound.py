import json
from pathlib import Path

import arcade

ROOT = Path(__file__).parent
SETTINGS_FILE = ROOT / "settings.json"
SOUNDS = ROOT / "assets" / "sounds"


class SoundManager:
    def __init__(self):
        self.volume = 0.5
        self.cache = {}
        self.music_name = None
        self.music_player = None
        try:
            saved = json.loads(SETTINGS_FILE.read_text(encoding="utf-8"))
            self.volume = max(0.0, min(1.0, float(saved["volume"])))
        except (OSError, ValueError, KeyError, TypeError):
            pass

    def load(self, name):
        if name not in self.cache:
            path = SOUNDS / name
            self.cache[name] = arcade.load_sound(path) if path.exists() else None
        return self.cache[name]

    def play_sfx(self, name):
        sound = self.load(name)
        if sound:
            sound.play(volume=self.volume)

    def play_music(self, name):
        if name == self.music_name:
            return
        if self.music_player:
            self.music_player.pause()
            self.music_player = None
        self.music_name = name
        sound = self.load(name)
        if sound:
            self.music_player = sound.play(volume=self.volume, loop=True)

    def change(self, delta):
        self.volume = round(max(0.0, min(1.0, self.volume + delta)), 1)
        if self.music_player:
            self.music_player.volume = self.volume
        SETTINGS_FILE.write_text(json.dumps({"volume": self.volume}), encoding="utf-8")


sounds = SoundManager()