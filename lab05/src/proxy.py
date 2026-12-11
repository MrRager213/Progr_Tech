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
