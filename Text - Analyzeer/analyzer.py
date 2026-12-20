"""Pure analysis: one function turns text into an immutable AnalysisResult (user-defined module)."""
import re
from dataclasses import dataclass

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
TOKEN_RE = re.compile(r"\S+")                 # anything between whitespace
EDGE_RE = re.compile(r"^\W+|\W+$")            # punctuation / symbols at the start or end of a token


def clean_word(token):
    """'Python,' -> 'python'. Punctuation inside a word (don't, well-known) is kept."""
    return EDGE_RE.sub("", token).lower()


@dataclass(frozen=True)
class AnalysisResult:
    lines: int
    characters: int
    words: tuple                 # every word, in order (tuple = cannot be changed by accident)
    emails: tuple                # unique email IDs, order of first appearance
    frequency: dict              # {word: count}

    @property
    def word_count(self):
        return len(self.words)

    @property
    def unique_words(self):
        return sorted(self.frequency)

    def top(self, n=5):
        return sorted(self.frequency.items(), key=lambda kv: (-kv[1], kv[0]))[:n]

    def count_of(self, word):
        return self.frequency.get(clean_word(word), 0)

    @property
    def longest_word(self):
        return max(self.unique_words, key=lambda w: (len(w), w), default="")

    @property
    def average_word_length(self):
        return round(sum(map(len, self.words)) / len(self.words), 2) if self.words else 0.0


def analyze(text):
    """Rules: emails removed before splitting, case ignored, punctuation around words ignored."""
    emails = tuple(dict.fromkeys(EMAIL_RE.findall(text)))
    without_emails = EMAIL_RE.sub(" ", text)
    words = tuple(w for w in map(clean_word, TOKEN_RE.findall(without_emails)) if w)
    frequency = {}
    for w in words:
        frequency[w] = frequency.get(w, 0) + 1
    return AnalysisResult(lines=len(text.splitlines()), characters=len(text),
                          words=words, emails=emails, frequency=frequency)
