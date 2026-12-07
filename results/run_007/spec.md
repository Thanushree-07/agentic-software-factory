**Overview**  
Create a simple utility that receives a user‑typed sentence and returns the total number of words it contains.  
The tool should handle basic punctuation and whitespace variations while providing an immediate count.  

**Requirements**  
1. **Input** – A single line of text entered by the user (string).  
2. **Processing** –  
   - Trim leading/trailing whitespace.  
   - Split the sentence on spaces and standard punctuation marks (e.g., commas, periods, exclamation points).  
   - Ignore empty tokens resulting from multiple consecutive delimiters.  
3. **Output** – An integer representing the count of valid words in the input sentence.  
4. **User Feedback** – Display the count in a clear, readable format (e.g., “Word count: 7”).  
5. **Error Handling** – If the input is empty or contains no words, return a count of 0 and a suitable message.  
6. **Performance** – Process the input instantly for typical sentence lengths (under 500 characters).  