# dev-toolkit

A small collection of Python utilities for everyday tasks.

## Requirements

Python 3. No external dependencies.

## Usage

Calculate the SHA-256 checksum of a local file:

```bash
python checksum.py config.json
```

Export a short Markdown note:

```bash
python notes_export.py "Daily notes" "Reviewed the latest changes."
```

The note is saved in `exports/` using the current date as its filename. Exporting another note on the same day replaces the previous one.

## Configuration

`config.json` contains the default author, output directory and date format.
