# Lab: Inheritance, Class Attributes, and Class Methods- Music Library System

### Setup

Ensure pipenv is installed correctly
Run pipenv shell to test with pytest or pytest -q

### Task

Build a song class. As a user, one should be able to:
* Build a song object
* See information about all songs
* Use methods that will add to the songs

### Design

* Song
  * Attributes
    * name
    * artist
    * genre
  * Class Attributes
    *  count
    *  genres
    *  artists
    *  genre_count
    *  artists_count
  * Class Methods
    * add_song_to_count
    * add_to _genres
    * add_to_artists
    * add_to_genre_count
    * add_to_artists_count

#### Class Methods

* Each of the class methods should trigger upon the new song being created.
* add_song_to_count
  * Increments the value of count by one
* add_to _genres
  * Adds any new genres to a class attribute genres
  * Ensure there are only unique genres - no duplicates!
* add_to_artists
  * Adds any new artistes to a class attribute artists
  * Ensure there are only unique artists - no duplicates!
* add_to_genre_count
  * Updates class attribute genre_count
  * Increments genre key by 1, if genre doesn’t exist in genre_count add the key and set it to 1
* add_to_artists_count
  * Updates class attribute artists_count
  * Increments artists key by 1, if artist doesn’t exist in artists_count add the key and set it to 1


