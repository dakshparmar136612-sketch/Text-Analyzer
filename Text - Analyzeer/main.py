"""Text File Analyzer - Version 3: dataclass result + pathlib + extras.
Run:  python main.py            (asks for the file name)
      python main.py sample.txt (skips the question)
"""
import argparse
import textwrap

import analyzer
import storage

TITLE = "===== TEXT FILE ANALYZER ====="


def ask(prompt):
    print(prompt)
    return input(">> ").strip()


class App:
    def __init__(self, path, text):
        self.path, self.text = path, text
        self.result = analyzer.analyze(text)
        # menu = tuple of (key, label, method) entries
        self.menu = (("1", "Display file", self.display), ("2", "Backup file", self.backup),
                     ("3", "File statistics", self.stats), ("4", "Unique words", self.unique),
                     ("5", "Word frequency", self.frequency), ("6", "Search a word", self.search),
                     ("7", "Extract email IDs", self.emails), ("8", "Save report", self.report),
                     ("0", "Exit", None))

    def display(self):
        print(f"\n--- {self.path} ---\n{self.text.rstrip(chr(10))}\n--- end of file ---")

    def backup(self):
        dest = ask("Enter backup file name:")
        try:
            try:
                storage.make_backup(self.path, dest)
            except FileExistsError:
                if ask(f"'{dest}' already exists. Overwrite it? (y/n):").lower() != "y":
                    print("Backup cancelled.")
                    return
                storage.make_backup(self.path, dest, overwrite=True)
            print(f"Backup saved as '{dest}'.")
        except (ValueError, OSError) as err:
            print(f"Backup failed: {err}")

    def stats(self):
        r = self.result
        print(f"Lines      : {r.lines}\nWords      : {r.word_count}\nCharacters : {r.characters}")
        print(f"Longest word        : {r.longest_word}\nAverage word length : {r.average_word_length}")

    def unique(self):
        words = self.result.unique_words
        print(textwrap.fill(", ".join(words), width=78))
        print(f"({len(words)} unique words)")

    def frequency(self):
        print(f"{'Word':<20}Count")
        for w in self.result.unique_words:
            print(f"{w:<20}{self.result.frequency[w]}")
        print("\nTop 5 most frequent words:")
        for rank, (w, c) in enumerate(self.result.top(5), 1):
            print(f"{rank}. {w} - {c}")

    def search(self):
        word = analyzer.clean_word(ask("Enter word:"))
        if not word:
            print("Please enter a valid word.")
            return
        n = self.result.count_of(word)
        print(f"'{word}' occurs {n} {'time' if n == 1 else 'times'}.")

    def emails(self):
        print("\n".join(self.result.emails) or "No email IDs found.")

    def report(self):
        try:
            print(f"Report saved as '{storage.save_report(self.path, self.result)}'.")
        except OSError as err:
            print(f"Could not save the report: {err}")

    def run(self):
        actions = {key: fn for key, _, fn in self.menu}
        while True:
            print(f"\n{TITLE}")
            print("\n".join(f"{k}. {label}" for k, label, _ in self.menu))
            try:
                choice = ask("Enter your choice:")
            except (EOFError, KeyboardInterrupt):
                choice = "0"
            if choice not in actions:
                print("Invalid choice. Please enter a number from 0 to 8.")
            elif choice == "0":
                print("Thank you for using Text File Analyzer.")
                return
            else:
                actions[choice]()


def open_file(first_try=None):
    name, prompt = first_try, "Enter file name:"
    while True:
        if name is None:
            name = ask(prompt)
        if name.lower() == "q":
            raise SystemExit("Goodbye.")
        try:
            return name, storage.read_text(name)
        except FileNotFoundError:
            print(f"Error: file '{name}' was not found.")
        except IsADirectoryError:
            print(f"Error: '{name}' is a folder, not a file.")
        except PermissionError:
            print(f"Error: no permission to read '{name}'.")
        except UnicodeDecodeError:
            print("Error: this is not a plain UTF-8 text file.")
        except storage.EmptyFileError:
            print(f"Error: '{name}' is empty. Please choose another file.")
        except (ValueError, OSError) as err:
            print(f"Error: {err}")
        name, prompt = None, "Enter file name (or q to quit):"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Text File Analyzer")
    parser.add_argument("file", nargs="?", help="text file to analyse (optional)")
    path, text = open_file(parser.parse_args().file)
    try:
        App(path, text).run()
    except KeyboardInterrupt:
        print("\nGoodbye.")
