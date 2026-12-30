# Crystal Cave

2D-игра на Python и библиотеке Arcade. Проект для Яндекс Лицея. 599 строк

## Об игре

Герой начинает путь на зелёной поляне и спускается всё глубже в пещеры, чтобы найти кристаллы.

## Уровни

1. **Green Meadow** — поляна, знакомство с управлением.
2. **Dark Cave** — тёмная пещера.
3. **Crystal Cave** — глубокая пещера с кристаллами.

## Управление

| Клавиша | Действие |
|---|---|
| ← → или A D | Движение |
| Пробел, W или ↑ | Прыжок |
| Esc | Пауза |

## Установка и запуск

Нужен установленный Python 3.

```bash
pip install -r requirements.txt
python main.py
```

## Структура проекта

```
CrystalCave/
├── assets/
│   ├── images/
│   │   ├── enemies/
│   │   │   ├── slime_walk_a.png
│   │   │   └── slime_walk_b.png
│   │   ├── player/
│   │   │   ├── idle.png
│   │   │   ├── jump.png
│   │   │   ├── walk_a.png
│   │   │   └── walk_b.png
│   │   ├── tiles/
│   │   │   └── spritesheet-tiles-default.png
│   │   ├── ui/
│   │   ├── background1.png
│   │   ├── background2.png
│   │   └── background3.png
│   ├── maps/
│   │   ├── level1.tmx
│   │   ├── level2.tmx
│   │   ├── level3.tmx
│   │   └── tiles.tsx
│   └── sounds/
│       ├── sfx_gem.ogg
│       ├── sfx_hurt.ogg
│       └── sfx_jump.ogg
├── entities/
│   ├── Enemy.py
│   └── Player.py
├── levels/
│   ├── CrystalCaveThird.py
│   ├── DarkCaveSecond.py
│   ├── GreenMeadowFirst.py
│   ├── LevelOver.py
│   ├── MainMenu.py
│   ├── Pause.py
│   └── ui.py
├── .gitignore
├── main.py
├── README.md
├── requirements.txt
├── settings.json
└── sound.py
```

## Автор

Тимофей Колесник