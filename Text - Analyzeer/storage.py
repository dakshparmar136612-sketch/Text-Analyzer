"""File handling with pathlib: read, back up, save timestamped reports (user-defined module)."""
import shutil
from datetime import datetime
from pathlib import Path


class EmptyFileError(Exception):
    pass


def read_text(path_text):
    """Return the text of a file. Raises FileNotFoundError, EmptyFileError, ... for the menu to handle."""
    if not path_text.strip():
        raise ValueError("No file name was entered.")
    text = Path(path_text).read_text(encoding="utf-8-sig")     # read-only access
    if not text.strip():
        raise EmptyFileError("The file is empty.")
    return text


def make_backup(source, destination_text, overwrite=False):
    src, dest = Path(source), Path(destination_text.strip())
    if not destination_text.strip():
        raise ValueError("Backup file name cannot be empty.")
    if dest.exists() and dest.samefile(src):
        raise ValueError("The backup name must be different from the original file name.")
    if dest.resolve() == src.resolve():
        raise ValueError("The backup name must be different from the original file name.")
    if dest.exists() and not overwrite:
        raise FileExistsError(str(dest))
    shutil.copy2(src, dest)
    return dest


def build_report(source, result, when):
    rows = ["TEXT FILE ANALYZER - REPORT", "=" * 40,
            "Generated on : " + when.strftime("%d-%m-%Y %H:%M:%S"),
            f"Source file  : {source}", "",
            "FILE STATISTICS",
            f"Lines               : {result.lines}",
            f"Words               : {result.word_count}",
            f"Characters          : {result.characters}",
            f"Longest word        : {result.longest_word}",
            f"Average word length : {result.average_word_length}", "",
            f"UNIQUE WORDS ({len(result.unique_words)})", ", ".join(result.unique_words), "",
            "WORD FREQUENCY"]
    rows += [f"{w:<20}{result.frequency[w]}" for w in result.unique_words]
    rows += ["", "TOP 5 MOST FREQUENT WORDS"]
    rows += [f"{i}. {w} ({c})" for i, (w, c) in enumerate(result.top(), 1)]
    rows += ["", f"EMAIL IDS ({len(result.emails)})"] + (list(result.emails) or ["None found"])
    return "\n".join(rows) + "\n"


def save_report(source, result, folder="reports"):
    """Writes reports/report_YYYYMMDD_HHMMSS.txt; never touches the input file."""
    when = datetime.now()
    out_dir = Path(folder)
    out_dir.mkdir(exist_ok=True)
    stamp = when.strftime("%Y%m%d_%H%M%S")
    target, n = out_dir / f"report_{stamp}.txt", 1
    while target.exists():
        target, n = out_dir / f"report_{stamp}_{n}.txt", n + 1
    target.write_text(build_report(source, result, when), encoding="utf-8")
    return target
