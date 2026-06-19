import os

import requests
import spotipy
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from spotipy.oauth2 import SpotifyOAuth


load_dotenv()

BILLBOARD_URL = "https://www.billboard.com/charts/hot-100"
SPOTIFY_SCOPE = "playlist-modify-private"
SPOTIFY_CACHE_PATH = ".cache/spotify_token.txt"
DEFAULT_REDIRECT_URI = "http://example.com"


def get_required_env(name):
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


def get_billboard_songs(date):
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:131.0) "
            "Gecko/20100101 Firefox/131.0"
        )
    }
    response = requests.get(f"{BILLBOARD_URL}/{date}", headers=headers, timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    return [song.get_text().strip() for song in soup.select("li ul li h3")]


def create_spotify_client():
    return spotipy.Spotify(
        auth_manager=SpotifyOAuth(
            scope=SPOTIFY_SCOPE,
            redirect_uri=os.getenv("SPOTIFY_REDIRECT_URI", DEFAULT_REDIRECT_URI),
            client_id=get_required_env("SPOTIFY_CLIENT_ID"),
            client_secret=get_required_env("SPOTIFY_CLIENT_SECRET"),
            show_dialog=True,
            cache_path=SPOTIFY_CACHE_PATH,
        )
    )


def find_song_uris(spotify_client, song_names, year):
    song_uris = []

    for song in song_names:
        result = spotify_client.search(q=f"track:{song} year:{year}", type="track")
        try:
            uri = result["tracks"]["items"][0]["uri"]
            song_uris.append(uri)
        except IndexError:
            print(f"{song} does not exist in Spotify. Skipped.")

    return song_uris


def main():
    date = input("Which year do you want to travel to? Type the date in this format YYYY-MM-DD: ")
    year = date.split("-")[0]

    song_names = get_billboard_songs(date)
    spotify_client = create_spotify_client()
    user_id = spotify_client.current_user()["id"]
    song_uris = find_song_uris(spotify_client, song_names, year)

    playlist = spotify_client.user_playlist_create(
        user=user_id,
        name=f"{date} Billboard 100",
        public=False,
    )
    spotify_client.playlist_add_items(playlist_id=playlist["id"], items=song_uris)

    print(f"Created playlist: {playlist['name']}")
    print(f"Added {len(song_uris)} songs.")


if __name__ == "__main__":
    main()
