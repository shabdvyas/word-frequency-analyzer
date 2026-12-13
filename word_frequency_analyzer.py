"""Word Frequency Analyzer — count the most common words in text or a file.

Usage:
    python word_frequency_analyzer.py "the cat sat on the mat"
    python word_frequency_analyzer.py --file essay.txt --top 10 --min-length 3
"""
import argparse
import re
import sys
from collections import Counter

STOPWORDS = {
    "a", "an", "the", "and", "or", "but", "if", "then", "of", "in", "on",
    "at", "to", "for", "with", "by", "is", "are", "was", "were", "be",
    "been", "it", "its", "this", "that", "these", "those", "i", "you",
    "he", "she", "we", "they", "as", "from", "not", "no",
}


def analyze(text, top=10, min_length=1, ignore_stopwords=False):
    """Return the `top` most common words as (word, count) pairs."""
    words = re.findall(r"[a-z']+", text.lower())
    words = [w.strip("'") for w in words if len(w.strip("'")) >= min_length]
    if ignore_stopwords:
        words = [w for w in words if w not in STOPWORDS]
    counts = Counter(words)
    return counts.most_common(top), len(words), len(counts)


def main():
    parser = argparse.ArgumentParser(description="Analyse word frequency in text.")
    parser.add_argument("text", nargs="?", help="Text to analyse")
    parser.add_argument("--file", help="Read text from a file instead")
    parser.add_argument("--top", type=int, default=10, help="Words to show")
    parser.add_argument("--min-length", type=int, default=1,
                        help="Ignore words shorter than this")
    parser.add_argument("--ignore-stopwords", action="store_true",
                        help="Skip common words like 'the' and 'and'")
    args = parser.parse_args()

    if args.file:
        try:
            with open(args.file, encoding="utf-8") as f:
                text = f.read()
        except FileNotFoundError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            sys.exit(1)
    elif args.text:
        text = args.text
    else:
        parser.error("Provide text or --file.")

    common, total, unique = analyze(text, args.top, args.min_length,
                                    args.ignore_stopwords)
    print(f"Total words: {total} | Unique words: {unique}")
    print(f"Top {len(common)} words:")
    for word, count in common:
        bar = "#" * count
        print(f"  {word:15} {count:4} {bar}")


if __name__ == "__main__":
    main()
