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

print("\nBridge")
headphones = Headphones()
speaker = SmartSpeaker()
print(StandardPlayer(headphones).start("Midnight City"))
print(ConcertPlayer(speaker).start("Midnight City"))

print("\nAdapter")
music_app = MusicApp()
vinyl_player = VinylPlayer()
vinyl_adapter = VinylPlayerAdapter(vinyl_player)
print(music_app.start_playback(vinyl_adapter, "Kind of Blue"))
