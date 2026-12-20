# Text File Analyzer - Version 3 (dataclass + pathlib)

A menu-driven Python program that reads a text file, backs it up, analyses its words, extracts email IDs with a regular expression and saves a timestamped report.

## How to run
```bash
python main.py
```
No extra libraries are needed (only Python 3.8+ standard library: `re`, `datetime`, `shutil`, `string`, `textwrap`, `dataclasses`, `pathlib`, `argparse`).
Type the name of a text file when asked (try `sample.txt`), then use the menu. Type `q` at the file prompt to quit.

## Menu
```
1. Display file          5. Word frequency
2. Backup file           6. Search a word
3. File statistics       7. Extract email IDs
4. Unique words          8. Save report
0. Exit
```
Any other input shows `Invalid choice. Please enter a number from 0 to 8.`

## Design
Analysis is one pure function, `analyze(text)`, that returns an immutable `AnalysisResult` dataclass. File work uses `pathlib`. The menu is a tuple of `(key, label, method)` entries. Extras: longest word, average word length, optional command-line file name (`python main.py sample.txt`) and reports stored in a `reports/` folder.

| File | Purpose |
|---|---|
| `main.py` | `App` class with the menu, argument parsing |
| `analyzer.py` | `AnalysisResult` dataclass and `analyze()` (regex based) |
| `storage.py` | Reading, backup and report saving with `pathlib` |

## Counting rules (as required)
* Case is ignored (`Python` = `python`).
* Punctuation around words is ignored (`Python,` becomes `python`).
* Email IDs are removed **before** the text is split into words, so they are not counted as words.
* Characters include spaces and newlines.

## Safety and error handling
* The original file is only ever opened for **reading**. The backup refuses a name that points to the original file, and asks before overwriting an existing backup. Reports get a new timestamped name each time.
* Handled: wrong file name, empty (or whitespace-only) file, a folder given as file name, unreadable / non-UTF-8 file, invalid menu choice, empty backup name, unwritable output.

## Files in this repository
| Item | Description |
|---|---|
| `sample.txt` | Input file (a few paragraphs and three made-up email IDs) |
| `empty.txt` | Empty file used to test the empty-file error |
| `sample_backup.txt` | Backup created by option 2 (byte-for-byte identical to `sample.txt`) |
| `reports/report_20261220_063239.txt` | Report created by option 8 |
| `screenshots/` | Output screenshots (see below) |
| `REPORT.md` | Short project report: problem, method, results, conclusion |

## Screenshots
The images show the program output for every menu option and for the error cases. They were rendered from the real program output with the same inputs shown after each `>>`.

**Option 1 (display) and option 2 (backup)**

![Option 1 (display) and option 2 (backup)](screenshots/01_display_and_backup.png)

**Option 3: lines, words, characters**

![Option 3: lines, words, characters](screenshots/02_file_statistics.png)

**Option 4: unique words in alphabetical order**

![Option 4: unique words in alphabetical order](screenshots/03_unique_words.png)

**Option 5: frequency of every word and the top 5**

![Option 5: frequency of every word and the top 5](screenshots/04_word_frequency_top5.png)

**Option 6: search, including a word that is not present**

![Option 6: search, including a word that is not present](screenshots/05_search_word.png)

**Options 7 and 8, and an invalid choice**

![Options 7 and 8, and an invalid choice](screenshots/06_emails_report_invalid_choice.png)

**Wrong file name, empty file, and refusal to overwrite the original**

![Wrong file name, empty file, and refusal to overwrite the original](screenshots/07_wrong_name_empty_file_no_overwrite.png)
