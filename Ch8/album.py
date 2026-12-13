def make_album(artist, title, songs=None):
    """Build a dictionary describing a music album."""
    album = {'artist': artist.title(), 'title': title.title()}
    if songs:
        album['songs'] = songs
    return album


album1 = make_album('taylor swift', 'folklore')
album2 = make_album('the beatles', 'abbey road')
album3 = make_album('adele', '25')
print(album1)
print(album2)
print(album3)

# includes the number of songs
album4 = make_album('pink floyd', 'the wall', songs=26)
print(album4)
