**files**  
1. `word_counter.py` – entry point, handles user interaction and output.  
2. `utils.py` – contains all processing functions.  

**functions**  

| name          | inputs | return value | description | invalid‑input behaviour |
|---------------|--------|--------------|-------------|------------------------|
| `get_input()` | none | `str` | Prompt the user on the console and return the raw input. | If the user sends EOF, return an empty string. |
| `trim_input(text)` | `text: str` | `str` | Remove leading and trailing whitespace from `text`. | If `text` is not a string, raise `TypeError` with message “Input must be a string.” |
| `split_words(text)` | `text: str` | `list[str]` | Split `text` on any whitespace sequence; consecutive spaces count as one separator. | If `text` is empty after trimming, return an empty list. |
| `clean_word(word)` | `word: str` | `str` | Strip leading and trailing punctuation (characters in `string.punctuation`) from `word`. | If `word` is not a string, raise `TypeError`. |
| `count_words(words)` | `words: list[str]` | `int` | Count the number of cleaned words; hyphenated compounds are kept as a single word because `split_words` does not split on `-`. | If `words` is not a list, raise `TypeError`. |
| `display_count(count)` | `count: int` | `None` | Print “Word count: X” where X is `count`. | If `count` is not an integer, raise `TypeError`. |

**data storage**  
The program keeps the word list in a local variable `words` inside `word_counter.py`.  
Structure: `words` is a `list` of cleaned word strings. No persistent storage is required.

**how to run**  
```bash
python word_counter.py
```
The script will prompt:  
```
Enter a sentence: 
```
After the user presses Enter, the program prints:  
```
Word count: N
```
If the user enters non‑string data (e.g., by piping a file that contains binary data), the program will output an error message and exit.