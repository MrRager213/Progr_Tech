# Лабораторная работа №5
<!-- -->

## Структурные паттерны проектирования на Python

**Дисциплина:** Технологии программирования<br>
**Студент:** Тодд Роман Ричардович<br>
**Группа:** БИВТ-25-4-6<br>
**Университет:** НИТУ МИСИС, Москва<br>
**Год:** 2026

## Цель работы

Изучить структурные паттерны проектирования и реализовать их на языке Python.

## Структура работы

```text
lab05/
├── README.md
├── pic1.png
├── pic2.png
├── pic3.png
└── src/
    ├── main.py
    ├── proxy.py
    ├── bridge.py
    └── adapter.py
```

## Реализованные паттерны

### Proxy (Заместитель)

В файле `proxy.py` показано открытие альбома в музыкальном приложении. Класс `AlbumProxy` хранит данные об альбоме, но сам объект `Album` создаёт только при первом вызове `show_tracks()`.

После первого открытия объект альбома остаётся внутри заместителя. Поэтому при повторном обращении список треков выводится без повторной загрузки.

### Bridge (Мост)

В файле `bridge.py` отдельно описаны устройство вывода звука и режим проигрывания. Классы `Headphones` и `SmartSpeaker` отвечают за устройство, а `StandardPlayer` и `ConcertPlayer` — за режим работы плеера.

Класс плеера получает устройство в конструкторе и передаёт ему выбранный режим. Поэтому новое устройство или режим можно добавить независимо друг от друга.

### Adapter (Адаптер)

В файле `adapter.py` музыкальное приложение работает со старым виниловым проигрывателем. Приложение ожидает объект с методом `play()`, а у проигрывателя есть только метод `put_record()`.

Класс `VinylPlayerAdapter` преобразует вызов `play()` в вызов `put_record()`. Благодаря адаптеру изменять код музыкального приложения и старого проигрывателя не нужно.

## Запуск программы

Из папки `lab05` нужно выполнить команду:

```powershell
python .\src\main.py
```

## Скриншоты выполнения

### Proxy

![Результат работы заместителя](./pic1.png)

### Bridge

![Результат работы моста](./pic2.png)

### Adapter

![Результат работы адаптера](./pic3.png)

## Результат работы

В работе реализованы паттерны Proxy, Bridge и Adapter. Для каждого паттерна создан отдельный пример, а его работа показана в файле `main.py`.

## Листинг программы

### `src/proxy.py`

```python
from abc import ABC, abstractmethod


class AlbumInterface(ABC):
    @abstractmethod
    def show_tracks(self):
        pass


class Album(AlbumInterface):
    def __init__(self, artist, title, tracks):
        print("Загружается список треков альбома: " + title)
        self.artist = artist
        self.title = title
        self.tracks = tracks

    def show_tracks(self):
        return self.artist + " — " + self.title + ": " + ", ".join(self.tracks)


class AlbumProxy(AlbumInterface):
    def __init__(self, artist, title, tracks):
        self.artist = artist
        self.title = title
        self.tracks = tracks
        self.album = None

    def show_tracks(self):
        if self.album is None:
            self.album = Album(self.artist, self.title, self.tracks)
        return self.album.show_tracks()
```

### `src/bridge.py`

```python
from abc import ABC, abstractmethod


class AudioDevice(ABC):
    @abstractmethod
    def play_sound(self, track, mode):
        pass


class Headphones(AudioDevice):
    def play_sound(self, track, mode):
        return "Наушники: " + track + ", " + mode


class SmartSpeaker(AudioDevice):
    def play_sound(self, track, mode):
        return "Умная колонка: " + track + ", " + mode


class Player(ABC):
    def __init__(self, device):
        self.device = device

    @abstractmethod
    def start(self, track):
        pass


class StandardPlayer(Player):
    def start(self, track):
        return self.device.play_sound(track, "обычный режим")


class ConcertPlayer(Player):
    def start(self, track):
        return self.device.play_sound(track, "концертный режим")
```

### `src/adapter.py`

```python
from abc import ABC, abstractmethod


class Playable(ABC):
    @abstractmethod
    def play(self, track):
        pass


class VinylPlayer:
    def put_record(self, record):
        return "Виниловый проигрыватель: поставлена пластинка " + record


class VinylPlayerAdapter(Playable):
    def __init__(self, vinyl_player):
        self.vinyl_player = vinyl_player

    def play(self, track):
        return self.vinyl_player.put_record(track)


class MusicApp:
    def start_playback(self, player, track):
        return player.play(track)
```

### `src/main.py`

```python
from adapter import MusicApp, VinylPlayer, VinylPlayerAdapter
from bridge import ConcertPlayer, Headphones, SmartSpeaker, StandardPlayer
from proxy import AlbumProxy


print("Proxy")
album = AlbumProxy(
    "Daft Punk",
    "Random Access Memories",
    ["Give Life Back to Music", "Instant Crush"],
)
print(album.show_tracks())
print("Повторное открытие альбома:")
print(album.show_tracks())

print("\\nBridge")
headphones = Headphones()
speaker = SmartSpeaker()
print(StandardPlayer(headphones).start("Midnight City"))
print(ConcertPlayer(speaker).start("Midnight City"))

print("\\nAdapter")
music_app = MusicApp()
vinyl_player = VinylPlayer()
vinyl_adapter = VinylPlayerAdapter(vinyl_player)
print(music_app.start_playback(vinyl_adapter, "Kind of Blue"))
```
