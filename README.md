<div align=center>
    <img src="images/zic.png" width=128 alt=logo>
    <h1>ZIC</h1>
    <p>A local-library desktop music player with album/genre browsing and genre-aware smart playlists.</p>

[![CI](https://github.com/zool-rig/zic/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/zool-rig/zic/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.13%2B-blue?logo=python&logoColor=white)
![PySide6](https://img.shields.io/badge/UI-PySide6-41cd52?logo=qt&logoColor=white)
![SQLite](https://img.shields.io/badge/database-SQLite-07405e?logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-green)
![PyPI](https://img.shields.io/pypi/v/zic-player)
![Downloads](https://img.shields.io/pypi/dm/zic-player)

![overview](images/overview.png)
</div>


## Features

- **Smart playlists that never run dry** : an album flows into the rest of the artist's discography, then into albums of *near* genres, then into a random selection (see [Smart playlists](#smart-playlists))
- **Mood-following shuffle** : the random playlist learns from what you listen to the end, and resets as soon as you skip (see [Mood](#mood))
- **Genre intelligence** : genre proximity is computed from your own library's co-occurrence patterns, not a fixed taxonomy (see [Genre Intelligence](#genre-intelligence))
- **Playlists from your folders** : each folder of `_playlists/` becomes a playlist, kept up to date by library scans (see [Your playlists](#your-playlists))
- **Global search** : find artists, albums, genres and songs as you type, forgiving accents, word order and small typos
- **Metadata editing** : fix song and album info from the app, optionally written back to your files' tags
- **Smooth crossfades** : songs blend into each other, outro into intro, skipping silences, while albums keep their own flow (see [Crossfade](#crossfade))
- Play local MP3/M4A music files, browse your albums, artists and genres
- Optional metadata enrichment and covers with the Discogs API (see [Discogs credentials](#discogs-credentials-optional))
- Library scans with live progress, in the terminal and in the app, that follow moved files and drop deleted ones
- Likes and plays history

## Prerequisites

- Python 3.13+
- **Audio codecs** : ZIC relies on Qt Multimedia to play MP3/M4A files, which in turn relies on system-level codecs (via FFmpeg on most platforms). If you get no sound with no error, install FFmpeg for your OS:

  | OS | Command |
  | - | - |
  | Linux (Debian/Ubuntu) | `sudo apt install ffmpeg` |
  | Linux (Arch) | `sudo pacman -S ffmpeg` |
  | macOS (Homebrew) | `brew install ffmpeg` (maybe no action needed) |
  | Windows | Usually bundled with Qt Multimedia, no action needed |

## Installation

### With `uv` (Recommended)

[uv](https://docs.astral.sh/uv/getting-started/installation/) is a faster and more convenient package manager than `pip`

```bash
# cd where you want to create the virtual env
uv venv zic-venv

source zic-venv/bin/activate # Linux/macOS
# zic-venv\Scripts\activate  # Windows

uv pip install zic-player
```

### Quick install

```bash
pip install zic-player
```

The package is named `zic-player` on PyPI; the app itself is launched with `zic`.

## Getting started

### Discogs credentials (optional)

Without Discogs, ZIC uses your files' tags and embedded covers only. With it, a scan also fills in, from Discogs, the genres of your albums, their year when the tags don't have it, and the covers missing from your files. Genres matter: they drive the [smart playlists](#smart-playlists) and the [mood](#mood).

To use it:

1. Sign in on [Discogs](https://www.discogs.com/), open **Settings > Developers** ([discogs.com/settings/developers](https://www.discogs.com/settings/developers)) and create an application.
2. Its page shows a **Consumer Key** and a **Consumer Secret**. Set them in these environment variables (or pass them to `zic ingest` with `-k` and `-t`):

   | Variable | Value |
   | - | - |
   | `ZIC_INGESTOR_DISCOGS_KEY` | the Consumer Key |
   | `ZIC_INGESTOR_DISCOGS_TOKEN` | the Consumer Secret |

   Linux/macOS, e.g. in `~/.profile` (read when you log in) :

   ```bash
   export ZIC_INGESTOR_DISCOGS_KEY="your Consumer Key"
   export ZIC_INGESTOR_DISCOGS_TOKEN="your Consumer Secret"
   ```

   Windows (PowerShell), saved for the apps started afterwards :

   ```powershell
   setx ZIC_INGESTOR_DISCOGS_KEY "your Consumer Key"
   setx ZIC_INGESTOR_DISCOGS_TOKEN "your Consumer Secret"
   ```

>[!IMPORTANT]
>The scans started from the app (**Database > Check for new songs** and **Full rescan**) see the variables of the environment the app was **launched** from. An app started from a desktop shortcut doesn't see variables exported in a terminal: set them where your session reads them (`~/.profile`, `setx`), or in the script your shortcut runs, then restart ZIC. For instance:
>
>```bash
>#!/usr/bin/env bash
>export ZIC_INGESTOR_DISCOGS_KEY="your Consumer Key"
>export ZIC_INGESTOR_DISCOGS_TOKEN="your Consumer Secret"
>exec zic "$@"
>```

A scan without credentials says so once, then goes on. If Discogs refuses them (e.g. the key and the secret are swapped), the scan warns once and goes on without Discogs.

Added your credentials after importing your library? Run a **Full rescan** to give the albums already imported their Discogs genres and missing covers.

### Import your library

```bash
zic ingest /path/to/your/library
```

### First launch

```bash
zic
```

The first time you launch ZIC, a welcome dialog will ask you to register where your MP3/M4A library and your database are located.

![first-launch](images/first-launch.png)

### Keep your library up to date

Use **Database > Check for new songs** in the app (or run `zic ingest` again). Only new and modified files are read, and a progress dialog shows the files left, the elapsed time and an estimate of the remaining time. Music keeps playing meanwhile, and the library can't be edited until the scan is over.

A scan also keeps the library in sync with your folders:

- **moved or renamed files** are recognized by their content and keep their plays and likes (as long as the file itself wasn't modified on the way)
- **deleted files** are removed from the library, along with the albums they leave empty
- if no audio file is found at all (e.g. an external drive that isn't mounted), nothing is removed

**Database > Full rescan** re-reads every file, e.g. after re-tagging files with another tool.

From the terminal, `zic ingest` shows the same progress in a live text interface, then a summary.

## Smart playlists

Whatever you start, ZIC keeps the music going with songs that make sense, instead of stopping at the end of an album or jumping to anything:

1. **The album** you started, in order (or shuffled, or from the song you picked)
2. **The rest of the artist's discography**
3. **Albums of near genres** : the album's genres and their closest neighbors in your [genre space](#genre-intelligence)
4. **A random selection**, which follows your current [mood](#mood)

Each step only kicks in when the previous one is exhausted, and songs already played in the playlist aren't picked again.

### Mood

The shuffle button starts a fully random playlist. Then, ZIC listens to how you listen:

- **Listening to a song to the end** sets the mood : the song's genres, extended to their near genres. The next songs are picked within that mood.
- **Skipping a song** resets the mood : the next pick is fully random again, until a song catches you.

The playlist drifts along with you: let a song play and you get more of its kind; skip and you're off somewhere else. The mood also drives the random step of the other playlists. When no song matches the mood anymore, ZIC falls back to a fully random pick.

> [!TIP]
> The mood relies on genre proximity: [compute genre positions](#computing-positions) once your library is imported.

## Your playlists

Each folder directly under `_playlists/`, at the root of your library, is a playlist named after the folder:

```
my-library/
├── Air/Moon Safari/...
└── _playlists/
    ├── Road trip/
    │   ├── 01 - first song.mp3
    │   └── 02 - second song.mp3
    └── Workout/...
```

Scan your library, then open them with the playlists button of the side bar. You can also create playlists right there, without any folder.

- **In the app** : create, rename or delete a playlist, reorder or remove its songs from its songs view, and add any song with the `+` button of its row (which can also create a playlist). This never touches your files: a removed song stays in your library, an added one isn't copied in the folder, and renaming a playlist doesn't rename its folder.
- **Deleting a playlist** keeps its songs, its folder and its files. As long as the folder is there, scans don't make the playlist come back: to get it back, rename the folder.
- **In the folder** : scans only apply what changed since the last one, and keep your edits in the app. A new file joins the end of the playlist, a deleted file removes its song, and a song you removed in the app stays out as long as its file doesn't change location.
- **Order** : when a playlist is created, by file name, numbers sorted by value (`2.mp3` before `10.mp3`). After that, renaming files doesn't reorder it. Subfolders are part of their playlist.
- **Copies** : a file identical to a song of your library is that song, with its plays and likes, and isn't listed twice. If the original is deleted, the copy takes over.
- **Songs only in a playlist** are songs like any other: their albums show up among your albums.
- **At the end of a playlist**, the music goes on with [near genres, then a random selection](#smart-playlists).
- **Renaming or deleting a folder** removes its playlist with its edits in the app. A renamed folder comes back as a new playlist, in file name order.

> [!NOTE]
> Copies are recognized by their whole content, tags included. A copy with different tags, including after editing the original's tags, is a separate song, whose album may show up twice.

## Search

The search bar of the album explorer finds **artists, albums, genres and songs** as you type, grouped by kind. It ignores case, accents and punctuation (`beyonce` finds *Beyoncé*), word order, and tolerates small typos in artist, album and genre names (`daft pnuk` finds *Daft Punk*).

- **An artist or a genre** filters the explorer
- **An album** opens it
- **A song** opens its album with the song highlighted

Use the arrow keys and Enter to pick a result. Pressing Enter without picking one filters the album explorer by the typed text.

## Editing metadata

The info buttons of the album view open a dialog for the album or for a song, showing its details (file, format, bitrate, plays, likes, dates...) and letting you edit:

- **Songs** : title, artist, track and disc numbers. A song can also be **hidden** from the library; hidden songs are listed in their album's info, where they can be shown again.
- **Albums** : name, album artist, year and genres. Giving an album the name and artist of another one merges them.

> [!IMPORTANT]
> By default, edits are also **written to the tags of your audio files**: they're kept on rescans and seen by other music players. You can turn this off in the dialog (the choice is remembered): your files are then left untouched, but a full rescan, or any change to a file, brings back the file's own tags.

## Crossfade

Turn it on in **Settings > Crossfade**: when a song ends on its own, the next one fades in over its last seconds instead of starting after it.

- Each song is analyzed once, at import, to find where its **sound really starts** (after a leading silence) and where it's **over** (the start of a trailing silence, or deep in its fade-out). The fade happens there, rather than over the file's last seconds, which are often silent.
- There's **no fade between consecutive tracks of an album**, which are meant to be heard back to back, nor when you change songs yourself.

Songs imported before this feature existed aren't analyzed yet: they fade over the end of their file until you run **Database > Analyze transitions** (or `zic analyze`), once. It uses every CPU core, and takes about half an hour for 7,000 songs on 4 cores.

## Genre Intelligence

Most music apps treat genres as a flat, external taxonomy. ZIC does something different: it computes how *your* genres relate to each other based on how they actually co-occur across your own albums.

### How it works

1. **Co-occurrence analysis** — ZIC looks at which genre tags appear together on the same albums in your library.
2. **Positive PMI (Pointwise Mutual Information)** — rather than raw counts (which would let generic tags like "rock" dominate purely through volume), ZIC measures how much more often two genres co-occur than pure chance would predict, with discounting to avoid overweighting rare pairs.
3. **Classical MDS (Multidimensional Scaling)** — the resulting similarity scores are projected into a compact set of coordinates per genre, positioning genres close together when they tend to appear side by side in your collection, and far apart when they don't.

These positions power the **genre-aware [smart playlists](#smart-playlists)** (finding "near genres" when an album and its artist's discography are exhausted) and the **[mood](#mood)**, and can be visualized directly.

### Computing positions

Run this after importing your library, and again whenever you've ingested enough new albums that genre relationships might have shifted:

```bash
zic genres compute ~/Music/.db
```

### Visualizing genre space

See how your own genres cluster together, in an interactive 2D plot opened in your browser:

```bash
zic genres vis ~/Music/.db
```

![genres-visualization](images/genres-vis.png)

>[!NOTE]
>These visualizations are in 2D, so they are partial representations of the real space which is in 8 dimensions

## Configuration

### App config

A toml file containing the library directory and database locations

| OS | Location |
| - | - |
| Linux | ~/.config/Zic/app_config.toml |
| Windows | %LOCALAPPDATA%\Zic\app_config.toml |
| Mac Os | ~/Library/Application Support/Zic/app_config.toml |

### User Config

When closed, ZIC saves your preferences (volume, sorting, hotkeys, whether edits are written to your files...) in a json file

| OS | Location |
| - | - |
| Linux | ~/.local/share/Zic/user_config.json |
| Windows | %LOCALAPPDATA%\Zic\user_config.json |
| Mac Os | ~/Library/Application Support/Zic/user_config.json |

### Ingestor environment variables

| Variable | Value |
| - | - |
| `ZIC_INGESTOR_DISCOGS_KEY` | Consumer Key of your Discogs application (optional) |
| `ZIC_INGESTOR_DISCOGS_TOKEN` | Consumer Secret of your Discogs application (optional) |

See [Discogs credentials](#discogs-credentials-optional) to get them and set them so that the app sees them.

### Hotkeys

| Key | Action |
| - | - |
| Space | Toggle play/pause |
| m | Mute |
| n | Next song |
| p | Previous song |
| F5 | Reload library |
| s | Shuffle playlist |
| Right arrow | Advance playback (5s) |
| Left arrow | Rewind playback (5s) |
| + | Volume up |
| - | Volume down |
| l | Like current song |
| d | Dislike current song |

## CLI Reference

```bash
❯ zic --help
Usage: zic [OPTIONS] [COMMAND] [ARGS]...

  A local-library desktop music player with album/genre browsing and genre-
  aware smart playlists.

Options:
  -V      Show the current version of ZIC
  --help  Show this message and exit.

Commands:
  analyze  Analyzes where songs really start and end, for smooth crossfades.
  genres   Manage genre proximity positions used to build genre-aware...
  ingest   Ingests an audio library (mp3/m4a) into a SQLite database.

  Run the GUI : zic
```

```bash
❯ zic ingest --help
Usage: zic ingest [OPTIONS] FOLDER

  Ingests an audio library (mp3/m4a) into a SQLite database.

Positional arguments:
  FOLDER  Root folder of the library to scan

Options:
  --db PATH                 Path to the SQLite database, default to
                            '$FOLDER/.db'
  --rescan                  Force re-parsing of every file, even unchanged
                            ones
  -k, --discogs-key TEXT    Consumer Key of your Discogs application
                            (optional, also read from
                            ZIC_INGESTOR_DISCOGS_KEY)
  -t, --discogs-token TEXT  Consumer Secret of your Discogs application
                            (optional, also read from
                            ZIC_INGESTOR_DISCOGS_TOKEN)
  --help                    Show this message and exit.
```

```bash
❯ zic analyze --help
Usage: zic analyze [OPTIONS] FOLDER

  Analyzes where songs really start and end, for smooth crossfades.

Positional arguments:
  FOLDER  Root folder of the library

Options:
  --db PATH  Path to the SQLite database, default to '$FOLDER/.db'
  --all      Analyze every song again, not only the ones never analyzed
  --help     Show this message and exit.
```

```bash
❯ zic genres --help
Commands:
  compute  Computes proximity positions for every genre in the library.
  vis      Opens an interactive 2D plot of the computed genre positions.
```

## Contributing

Contributions are welcome !

### Installation

1. Clone this repository
2. cd into `zic`
3. Create a venv

```bash
uv venv
source .venv/bin/activate # Linux/macOS
# .venv\Scripts\activate  # Windows
```

4. Install zic as editable package

```bash
uv pip install -e .
```

### Debug

You can set the `ZIC_DEVEL=1` env var to activate the debug level of logging.

### Run tests and checks

`uv sync` installs the development tools (pytest, ruff) along with ZIC. The same checks run on every push and pull request to `main` (see [.github/workflows/ci.yml](.github/workflows/ci.yml)):

```bash
uv run ruff check src tests          # lint
uv run ruff format --check src tests # formatting (`ruff format src tests` to fix it)
uv run pytest                        # tests
```

### Releasing

1. In `pyproject.toml`, bump `version` and set the `release-date:` keyword to the release day (it's shown in the About dialog), then merge to `main`.
2. Tag the merged commit and push the tag:

   ```bash
   git tag v0.2.0
   git push origin v0.2.0
   ```

The [release workflow](.github/workflows/release.yml) then runs the CI again, checks that the tag matches the version and that the release date is today, builds the package, publishes it to PyPI (once approved in the `pypi` environment) and creates the GitHub release.

Creating the release from GitHub's interface instead works too: it creates the tag, which starts the same workflow, and the files are attached to your release.

### Database schema

Existing databases are upgraded in place when the app or a command opens them, so users never lose their plays, likes and edits. To change the schema:

1. Append the SQL statements of the change to `MIGRATIONS` in [`db_utils.py`](src/zic/utils/db_utils.py) (never edit a released migration).
2. Make the same change in [`schema.sql`](src/zic/schema.sql), which describes the latest version for fresh databases, and bump its `PRAGMA user_version` to the number of migrations.

The tests check that a database created with the first released schema ([`tests/data/schema_v0.sql`](tests/data/schema_v0.sql)) and migrated ends up with the same columns as a fresh one.

## License

See [LICENSE](LICENSE).
