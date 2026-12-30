# Crystal Cave

2D-игра на Python и библиотеке Arcade. Проект для Яндекс Лицея.

## Об игре

Герой начинает путь на зелёной поляне и спускается всё глубже в пещеры, чтобы найти кристаллы.

## Уровни

1. **Green Meadow** — поляна, знакомство с управлением.
2. **Dark Cave** — тёмная пещера.
3. **Crystal Cave** — глубокая пещера с кристаллами.

## Управление

| Клавиша | Действие |
|---|---|
| ← → | Движение |
| Пробел | Прыжок |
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
│   ├── maps/
│   └── sounds/
├── entities/
│   ├── Enemy.py
│   ├── Gems.py
│   └── Player.py
├── levels/
│   ├── CrystalCaveThird.py
│   ├── DarkCaveSecond.py
│   ├── GreenMeadowFirst.py
│   ├── LevelOver.py
│   ├── MainMenu.py
│   └── Pause.py
├── main.py
├── README.md
└── requirements.txt
```

## Автор

Тимофей Колесник