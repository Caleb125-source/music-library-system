# Music Library System
# Purpose: Song class that tracks individual song data AND global
#          catalog insights across every song ever created.


class Song:
    """
    Represents a single song in the MusicTech streaming library.

    Every time a new Song is instantiated, five class-level attributes
    are automatically updated, keeping the catalog analytics in sync.

    Instance Attributes:
    --------------------
    name   (str) : The title of the song
    artist (str) : The performing artist
    genre  (str) : The musical genre  e.g. "Rap", "Pop", "Rock"

    Class Attributes:
    -----------------
    count        (int)  : Total number of Song objects created
    genres       (list) : Unique genre names across all songs
    artists      (list) : Unique artist names across all songs
    genre_count  (dict) : Maps genre  → song count  {"Rap": 1, "Pop": 3}
    artist_count (dict) : Maps artist → song count  {"Beyonce": 1, "Jay Z": 1}
    """

    # ── Class-level attributes ─────────────────────────────────────────────
    # NOTE: the test file resets count, genre_count, and artist_count to
    # 0 / {} / {} at import time, then creates 3 songs at class scope,
    # so by the time any test method runs, count is already 3.
    count = 0             # running total of all Song instances
    genres = []           # deduplicated list of every genre seen so far
    artists = []          # deduplicated list of every artist seen so far
    genre_count = {}      # frequency map → genre  : number of songs
    artist_count = {}     # frequency map → artist : number of songs
    #                       ↑ named artist_count NOT artists_count
    #                         to match the test file exactly

    # ── Constructor ────────────────────────────────────────────────────────
    def __init__(self, name, artist, genre):
        """
        Creates a Song instance and immediately updates all five
        class-level tracking attributes.

        Args:
            name   (str): Song title
            artist (str): Artist / band name
            genre  (str): Musical genre
        """
        # Store instance data
        self.name = name
        self.artist = artist
        self.genre = genre

        # ── Auto-trigger all class methods on every instantiation ──────────
        # Order matters: count first so it's always accurate,
        # then lists, then frequency maps.
        Song.add_song_to_count()           # 1. bump total song counter
        Song.add_to_genres(genre)          # 2. register genre if new
        Song.add_to_artists(artist)        # 3. register artist if new
        Song.add_to_genre_count(genre)     # 4. increment genre frequency
        Song.add_to_artists_count(artist)  # 5. increment artist frequency

    # ── Class Methods ──────────────────────────────────────────────────────
    # @classmethod receives the class itself as the first argument (cls).
    # This lets the methods read and write class-level attributes without
    # needing a specific instance.

    @classmethod
    def add_song_to_count(cls):
        """
        Increments Song.count by 1.
        Called on every instantiation so count always equals the
        total number of Song objects ever created.
        """
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        """
        Appends genre to Song.genres only if it isn't already present.
        Guarantees Song.genres contains unique values — no duplicates.

        Args:
            genre (str): Genre of the newly created song.
        """
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        """
        Appends artist to Song.artists only if it isn't already present.
        Guarantees Song.artists contains unique values — no duplicates.

        Args:
            artist (str): Artist of the newly created song.
        """
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        """
        Increments the genre's value in Song.genre_count by 1.
        If the genre doesn't exist yet, it is added with a value of 1.

        Result shape: {"Rap": 1, "Pop": 3, "Rock": 1}

        Args:
            genre (str): Genre of the newly created song.
        """
        if genre in cls.genre_count:
            cls.genre_count[genre] += 1   # seen before — increment
        else:
            cls.genre_count[genre] = 1    # first song of this genre

    @classmethod
    def add_to_artists_count(cls, artist):
        """
        Increments the artist's value in Song.artist_count by 1.
        If the artist doesn't exist yet, it is added with a value of 1.

        Result shape: {"Jay Z": 1, "Beyonce": 1, "Hall and Oates": 2}

        Args:
            artist (str): Artist of the newly created song.
        """
        if artist in cls.artist_count:
            cls.artist_count[artist] += 1   # seen before — increment
        else:
            cls.artist_count[artist] = 1    # first song by this artist
