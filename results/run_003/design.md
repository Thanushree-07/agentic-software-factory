**files**  
- `main.py` – entry point, handles user interaction and calls processing functions.  
- `processor.py` – contains the core word‑count logic.  

**functions**  
1. `prompt_sentence() -> str`  
   - Shows a prompt “Enter a sentence: ” and reads a line from stdin.  
   - Returns the raw input string (may be empty).  

2. `clean_input(text: str) -> str`  
   - Trims leading and trailing whitespace from *text*.  
   - Returns the trimmed string.  
   - If *text* is not a string, raises `TypeError`.  

3. `split_tokens(cleaned: str) -> list[str]`  
   - Splits *cleaned* on any whitespace (`str.split()`), which treats consecutive whitespace as a single separator.  
   - Returns a list of non‑empty tokens.  
   - If *cleaned* is empty, returns an empty list.  

4. `count_words(tokens: list[str]) -> int`  
   - Returns `len(tokens)`.  
   - If *tokens* is not a list, raises `TypeError`.  

5. `display_count(count: int) -> None`  
   - Prints “Word count: X” where X is *count*.  
   - If *count* is negative or not an int, raises `ValueError`.  

6. `run_loop() -> None` *(optional repeat feature)*  
   - Calls the above functions in order, displays the result, then asks “Again? (y/n): ”.  
   - Repeats while the user enters ‘y’ (case‑insensitive).  
   - Handles invalid responses by treating any non‑‘y’ as exit.  

**data storage**  
- No persistent storage required. All data (input string, token list, count) lives only in memory during a single execution of the program.  

**how to run**  
```bash
python main.py
```  
- The program prints the prompt, the user types a sentence, and the word count is shown.  
- To repeat, answer “y” when prompted; otherwise the program exits.  