# Bingo CLI

A simple command line tool that generates randomized bingo boards from a challenge list.

The tool reads challenges from a text file and generates a CSV bingo board based on difficulty presets.

---

# Features

* Generate randomized bingo boards
* Difficulty presets (`easy`, `medium`, `hard`)
* Custom board size
* Custom board name
* Challenge pool loaded from a text file
* CLI interface (`bingo` command)
* Editable install for development

---

# Installation

FIRST OF ALL CHANGE THE ROOT FOLDER TO YOUR PROJECTS ROOT FOLDER IN THE PYTHON SCRIPT

## Install with pipx (recommended)

`pipx` installs CLI tools in isolated environments and exposes them globally.

Install `pipx` first:

```bash
python -m pip install --user pipx
python -m pipx ensurepath
```

Restart your terminal afterwards.

Then install the tool:

```bash
pipx install .
```

You can now run:

```bash
bingo
```

from anywhere in your terminal.

---

# Development Install (Editable Mode)

If you want to modify the source code and immediately test your changes, install the tool in **editable mode**:

```bash
pipx install -e .
```

Now the installed CLI command will directly use your local source code.

This means:

* edit the Python files
* run `bingo`
* changes take effect immediately

No reinstall required.

---

# Usage

Generate a bingo board:

```bash
bingo
```

Generate with difficulty preset:

```bash
bingo -d easy
bingo -d medium
bingo -d hard
```

Specify board size:

```bash
bingo -s 5
```

Specify board name:

```bash
bingo -n my_board
```

Use a custom challenge file:

```bash
bingo -p custom_challenges.txt
```

Example:

```bash
bingo -d hard -s 5 -n speedrun_board
```

---

# Challenge File Format

The challenge file is a text file where each line starts with a difficulty prefix:

```
easy: craft an iron pickaxe
easy: find a village
medium: enter the nether
medium: brew a potion
hard: kill the ender dragon
hard: build a beacon
```

Supported prefixes:

```
easy:
medium:
hard:
```

---

# Project Structure

```
bingo/
│
├─ bingo/
│  ├─ __init__.py
│  └─ main.py
│
├─ source/
│  └─ challenges.txt
│
├─ Generated Bingos/
│
├─ pyproject.toml
└─ README.md
```

---

# Output

Generated bingo boards are saved as CSV files:

```
Generated Bingos/Bingo_<name>.csv
```

These files can be opened with Excel, LibreOffice, or any spreadsheet software.

---

# Requirements

* Python 3.10+
* pipx (recommended)

---

# License

MIT License
