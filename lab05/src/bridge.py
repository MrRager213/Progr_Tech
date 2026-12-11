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
