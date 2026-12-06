# Marshall Clawd Andie A. Mergillano

from Falla import Playlist
from Tria import Song

def main():
  playlist = PLaylist()
  while True:
    print("\n---Music Playlist Menu---")
    print(f"Total songs: {playlist.count()}")
    choice = input("What would you like to do?(add, get, get all, remove or exit)").strip().lower()

    if choice == "add":
      title = input("Enter song title: ")
      artist = input("Enter artist: ")
      album = input("Enter album: ")
      duration = input("Enter song duration: ")
      language = input("Enter language: ")
      new_song = Song(title, album, duration, language)
      playlist.add(new_song)
      print(f"{title} has been added to the playlist")
      
    elif choice == "get":
      search_title = input("Enter the song title to look for: ")
      song = playlist.getBy(search_title)
      if song:
          print("\n--- Song Details ---")
          print(f"Title: {song.title}")
          print(f"Artist: {song.artist}")
          print(f"Album: {song.album}")
          print(f"Duration: {song.duration}")
          print(f"Language: {song.language}")
      else:
          print("This song is not in the playlist")
        
   elif choice == "get all":
      songs = playlist.getAll()
      if not songs:
          print("The playlist is currently empty.")
      else:
          print("\n--- All Songs ---")
          for song in songs:
            print(song)
            
    elif choice == "remove":
        remove_title = input("Enter the song title you want to remove: ")

        if playlist.removeBy(remove_title):
          print(f"'{remove_title}' was successfully removed.")
        else:
          print("Song cannot be found. Nothing was removed.")

    elif choice == "exit":
        print("Goodbye!")
            break

    else:
        print("Invalid choice. Please enter add, get, get all, remove, or exit.")

if _name_ == "_main_":
    main()
