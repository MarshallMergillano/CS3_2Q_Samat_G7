# Jasmine Kaylee M. Falla

class Playlist:
    def __init__(self):
        self.songs = []  # Stores all the songs added to the playlist

    # Adds a new song to the playlist
    def add(self, song):
        self.songs.append(song)
        return True

    # Looks for a song with the given title
    def getBy(self, title):
        for song in self.songs:
            if song.title.lower() == title.lower():
                return song
        return None

    # Gets the list of all songs currently in the playlist
    def getAll(self):
        return self.songs

    # Finds and removes the song with the specified title
    def removeBy(self, title):
        for song in self.songs:
            if song.title.lower() == title.lower():
                self.songs.remove(song)
                return True
        return False

    # Counts how many songs are currently in the playlist
    def count(self):
        return len(self.songs)
