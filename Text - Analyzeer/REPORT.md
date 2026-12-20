# Project Report: Text File Analyzer (Version 3 (dataclass + pathlib))

## 1. Problem
Text files such as notes, logs and reports often need quick analysis. The task is to build a menu-driven Python application that reads a text file, makes a safe backup, counts lines, words and characters, lists unique words, shows word frequencies and the five most frequent words, searches for a word, extracts email IDs with a regular expression and saves a report with the current date and time. The original file must never be overwritten, and the program must handle a missing file, an empty file and invalid menu choices.

## 2. Method
**Design.** Analysis is one pure function, `analyze(text)`, that returns an immutable `AnalysisResult` dataclass. File work uses `pathlib`. The menu is a tuple of `(key, label, method)` entries. Extras: longest word, average word length, optional command-line file name (`python main.py sample.txt`) and reports stored in a `reports/` folder.

**Reading and backup.** The file is opened in read-only mode (`"r"`) and its text is kept in memory. Option 2 asks for a backup name and copies the file with `shutil.copy2`. Before copying, the program checks that the backup name is not the same file as the original and asks before replacing an existing backup.

**Word rules.** The text is first cleaned of email IDs, converted to lower case and split on whitespace; punctuation is stripped from the start and end of each piece. Pieces that become empty (for example a lone dash) are dropped. The counts are held in a dictionary `{word: count}`. Unique words come from the dictionary keys sorted alphabetically. The top five are sorted by count (highest first), and words with equal counts are listed alphabetically.

**Email extraction.** The `re` module is used with the pattern `[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}`: a user name, an `@`, a domain and a top-level domain of at least two letters. Repeated addresses are shown once, in the order they first appear.

**Report.** Option 8 writes a file named `report_YYYYMMDD_HHMMSS.txt` using the `datetime` module; the header also contains the generated date and time. The report holds the statistics, unique words, word frequency, top five and email IDs.

**Error handling.** `try/except` handles a missing file, a folder given as a file name, permission and encoding errors, an empty file, an invalid backup name and an invalid menu choice. After an error the program asks again instead of stopping.

## 3. Results
Input file `sample.txt` (4 paragraphs, 3 different made-up email addresses):

| Measure | Result |
|---|---|
| Lines | 7 |
| Words (after removing emails) | 92 |
| Characters (with spaces and newlines) | 671 |
| Unique words | 68 |
| Occurrences of `python` | 4 |
| Occurrences of `java` | 0 |
| Email IDs | `info@example.com`, `support@python-learners.org`, `Jane.Doe99@mail.example.co.in` |

Five most frequent words: the (6), practice (4), python (4), a (3), and (3).

I also checked the program with the small example from the assignment sheet (`Python is easy. Python is powerful.` and `Contact: info@example.com`). It printed 2 lines, 7 words, the unique words `contact, easy, is, powerful, python`, `'python' occurs 2 times.`, the email `info@example.com` and the invalid-choice message, exactly as in the sample output.

**Tests**

| Test | Input | Result |
|---|---|---|
| Normal file | `sample.txt` | All options work (screenshots 01-06) |
| Wrong file name | `missing.txt` | `Error: file 'missing.txt' was not found.` and the program asks again |
| Empty file | `empty.txt` | `Error: 'empty.txt' is empty.` and the program asks again |
| Invalid menu choice | `9`, `abc` | `Invalid choice. Please enter a number from 0 to 8.` |
| Backup with the original's name | `sample.txt` | Refused; the original is untouched |
| Word not in the file | `java` | `'java' occurs 0 times.` |
| Original unchanged | after all tests | SHA-256 of `sample.txt` identical before and after; `sample_backup.txt` identical to it |

## 4. Conclusion
The application meets all eight functional requirements and the technical requirements: it uses a menu loop, classes (`App`, `AnalysisResult` (dataclass)), user-defined modules, strings, lists and dictionaries, the `re` and `datetime` modules, exception handling and file handling, and it never writes to the original file. Removing email IDs before splitting prevents addresses from being counted as words, and cleaning words the same way for the text and for the search term makes searches case- and punctuation-insensitive.

**Limitations.** Words are separated by whitespace, so text joined by a slash such as `and/or` is treated as one piece in the simple versions; hyphenated words such as `well-known` stay as one word; the program expects UTF-8 text; the email pattern covers common addresses, not every address allowed by the email standard. Possible improvements are a stop-word filter, support for other encodings and exporting the report to CSV.
