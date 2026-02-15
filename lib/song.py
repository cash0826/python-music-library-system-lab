# Attributes: name, artist, genre
# Class Attributes: count, genres, artists, genre_count, artist_count
# Class Methods: add_song_to_count, add_to_genres, add_to_artists, add_to_genre_count, add_to_artist_count

class Song:
    # total number of song instances created
    count = 0

    # the dictionaries used by the instructor's tests; the tests themselves
    # reassign ``genre_count`` and ``artist_count`` when they're run, so we
    # maintain them here as well.
    artists = {}
    genres = {}
    genre_count = {}
    artist_count = {}

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        
    @classmethod
    def add_song_to_count(cls):
        cls.count += 1 # how to select between cls and the name of the class (Song)?s
    
    @classmethod
    def add_to_genres(cls, genre):
        # check whether we've seen this genre before; if so increment, otherwise
        # create a new entry with a count of 1.  We maintain two parallel
        # dictionaries because the unit tests expect ``Song.genres`` to contain
        # the keys and ``Song.genre_count`` to map them to counts.
        if genre in cls.genres:
            cls.add_to_genre_count(genre)
        else:
            cls.genres[genre] = 1
            cls.genre_count[genre] = 1
    
    @classmethod
    def add_to_artists(cls, artist):
        # similar logic to genres; keep artist_count in sync as well.
        if artist in cls.artists:
            cls.add_to_artist_count(artist)
        else:
            cls.artists[artist] = 1
            cls.artist_count[artist] = 1
    
    @classmethod
    def add_to_genre_count(cls, genre):
        cls.genres[genre] += 1
        cls.genre_count[genre] += 1
    
    @classmethod
    def add_to_artist_count(cls, artist):
        cls.artists[artist] += 1
        cls.artist_count[artist] += 1
    
if __name__ == "__main__":
    lovesong = Song("Lovesong", "The Cure", "Alternative")
    sea_swallow_me = Song("Sea, Swallow Me", "Cocteau Twins", "Shoegaze")
    nice_dream = Song("Nice Dream", "Radiohead", "Alternative")
    print(Song.genres)  # Output should be two genres: Alternative=2, Shoegaze=1
    print(Song.genre_count)
    fake_plastic_trees = Song("Fake Plastic Trees", "Radiohead", "Alternative")
    just_like_heaven = Song("Just Like Heaven", "The Cure", "Pop")
    print(Song.artists)  # Expect three artists: Cure=1, Cocteau Twins=1, Radiohead=2
    print(Song.artist_count)

