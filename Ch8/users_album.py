def make_album(artist, title, songs=None):
    """Build a dictionary describing a music album."""
    album = {'artist': artist.title(), 'title': title.title()}
    if songs:
        album['songs'] = songs
    return album

print("Enter album information. Type 'q' at any time to quit.")

while True:
    artist = input("\nArtist name: ")
    if artist == 'q':
        break

    title = input("Album title: ")
    if title == 'q':
        break

    album = make_album(artist, title)
    print(album)

print("\nGoodbye!")