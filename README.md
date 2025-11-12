# pygrep

A simple Python command-line tool that mimics the core functionality of the `grep` command. This project was built to practice file I/O, argument parsing with `argparse`, and regex.

## Features

* Searches for a regex pattern in a text file.
* Prints all matching lines.
* Supports inverted matching (printing non-matching lines) with the `-v` flag.

## How to Use

1.  Clone the repository (or just download `my_grep.py`).
2.  Run the script from your terminal.

### Examples

**Basic Search:**
(Find all lines containing "hello" in the file `example.txt`)
```bash
python my_grep.py "hello" example.txt
