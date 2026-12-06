# Marshall Clawd Andie A. Mergillano

from Falla import Playlist
from Tria import Song

playlist = Playlist()

while True:
  print("\nWhat would you like to do? (add, get, get all, remove, exit)")
  action = input("Your choice: ").lower()
  
 

  if action == "add":
    title = input("Enter title: ")
    artist = input("Enter artist: ")
    album = input("Enter album: ")
    duration = input("Enter duration: ")
    language = input("Enter language: ")

    song = Song(title, artist, album, duration, language)
    playlist.add(song)
    print("Song added to playlist.")

  elif action == "get":
    title = input("Enter song title to get: ")
    found = playlist.getBy(title)
    if found:
        print(found)
        print(f"Title: {song.title}")
        print(f"Artist: {song.artist}")
        print(f"Album: {song.album}")
        print(f"Duration: {song.duration}")
        print(f"Language: {song.language}")
    else:
      print("Song not found.")

  elif action == "get all":
    songs = playlist.getAll()
    if songs:
      for song in songs:
        print(song)
    else:
      print("Playlist is empty.")

  elif action == "remove":
    title = input("Enter song title to remove: ")
    if playlist.removeBy(title):
      print("Song removed from playlist.")
    else:
      print("Song not found.")

  elif action == "exit":
    print("Exiting program.")
    break

  else:
    print("Invalid option. Please choose add, get, get all, remove, count, or exit.")
