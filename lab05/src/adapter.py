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
