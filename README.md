# sendCommit

Small Python script to add, commit and push changes (git) in an Obsidian directory specified by an environment variable.

## Description

`sendCommit.py` automates `git add .`, `git commit -m "<timestamp>"`, `git pull --rebase` and `git push` in the directory provided via the `OBSIDIAN_FULL_PATH` environment variable. It is intended to simplify automatic commits for your Obsidian vault.

## Prerequisites

- Python 3.8 or newer
- Git installed and configured
- An environment variable `OBSIDIAN_FULL_PATH` pointing to your Obsidian folder
- Dependencies (see `requirements.txt`)

Note: `requirements.txt` currently lists `python-dotenv`. If you run into issues, install it explicitly:

```powershell
pip install python-dotenv
```

## Installation

Follow the OS-specific instructions below.

### Windows (PowerShell)

1. Clone or copy this repository.
2. (Optional) Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
pip install -r requirements.txt
```

4. Create a `.env` file in the project root with the variable (use your actual path):

```
OBSIDIAN_FULL_PATH=C:\path\to\your\obsidian\vault
```

### Unix / macOS (bash)

1. Clone or copy this repository.
2. (Optional) Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root with the variable (use your actual path):

```
OBSIDIAN_FULL_PATH=/path/to/your/obsidian/vault
```

## Usage

On Windows (PowerShell):

```powershell
python ./sendCommit.py
```

On macOS/Linux:

```bash
python3 sendCommit.py
```

## Contributing

Feel free to open issues or submit PRs to improve error handling, logging, or add a dry-run option.

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
