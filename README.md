# Musical Time Machine

A Python automation project that creates a private Spotify playlist from the Billboard Hot 100 chart for a selected date.

The user enters a date, the script scrapes Billboard's Hot 100 songs for that date, searches for the tracks on Spotify, and creates a private playlist in the user's Spotify account.

## Features

- Scrapes Billboard Hot 100 chart data
- Searches Spotify tracks by song title and year
- Creates a private Spotify playlist
- Adds matched songs to the playlist
- Uses environment variables for Spotify credentials
- Stores local OAuth cache outside Git

## Technologies

- Python 3
- Beautiful Soup
- Requests
- Spotipy
- Spotify Web API
- python-dotenv

## Project Structure

```text
musical_time_machine/
|-- main.py
|-- requirements.txt
|-- .env.example
|-- .gitignore
`-- README.md
```

## Setup

1. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

3. Create a Spotify app in the Spotify Developer Dashboard.

4. Create a `.env` file based on `.env.example`:

```env
SPOTIFY_CLIENT_ID=your-client-id-here
SPOTIFY_CLIENT_SECRET=your-client-secret-here
SPOTIFY_REDIRECT_URI=http://example.com
```

5. Run the script:

```bash
python main.py
```

6. Enter a date in this format:

```text
YYYY-MM-DD
```

Example:

```text
2000-08-12
```

## Important

Do not commit your `.env` file or Spotify OAuth token cache. They are ignored by `.gitignore`.

## Notes

This is a learning project focused on web scraping, third-party API integration, OAuth, environment variables, and Python automation.

