# Word Frequency Analyzer

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

Count the most common words in any text or file, with totals, unique-word counts, and a simple bar chart.

## Features

- Top-N most frequent words with counts and bar chart
- Total and unique word counts
- `--ignore-stopwords` skips common words like "the" and "and"
- `--min-length` filters out short words; analyse a file with `--file`

## How to Run

```bash
python word_frequency_analyzer.py "the cat sat on the mat, the cat slept"
python word_frequency_analyzer.py --file essay.txt --top 10 --ignore-stopwords
```

## Example Output

```
Total words: 9 | Unique words: 6
Top 6 words:
  the             3 ###
  cat             2 ##
  sat             1 #
```

## Author

**Shabd Vyas** — Junior AI Engineer
