<h1 align="center">File Organizer</h1>

<p align="center">A safe command-line utility that sorts files into configurable folders by extension.</p>

## Features

- Recursive or non-recursive scanning
- Document, image, audio, video, archive, code, and fallback categories
- Dry-run preview before filesystem changes
- Undo for the last run
- Collision-safe renaming instead of overwriting files
- Hidden-file exclusion and automated tests

## Usage

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py sample_downloads --dry-run
python main.py sample_downloads
python main.py sample_downloads --undo
```

Always inspect a dry run before organizing important data.

## Default categories

| Folder | Example extensions |
|---|---|
| `Documents` | PDF, TXT, DOCX, CSV, XLSX, PPTX |
| `Images` | JPG, PNG, GIF, SVG, WEBP |
| `Audio` | MP3, WAV, AAC, FLAC, M4A |
| `Video` | MP4, MOV, AVI, MKV, WEBM |
| `Archives` | ZIP, TAR, GZ, 7Z, RAR |
| `Code` | Python, JavaScript, TypeScript, Java, C/C++, HTML, CSS |
| `Other` | Unrecognized extensions |

## Structure

```text
organizer/        Core scanner, categorizer, mover, configuration, and utilities
sample_downloads/ Safe sample files
tests/            Pytest test suite
main.py           Command-line entry point
```

## Tests

```bash
pytest -q
```

## License

No license has been selected. Add one before permitting reuse or redistribution.

## Author

**Lingareddy Dhanush** · [GitHub](https://github.com/Dhanush-245)
