**Overview**  
Create a simple utility that receives a user‑typed sentence and returns the total number of words it contains. The tool should handle basic punctuation and whitespace variations.

**Requirements**

1. **Input**  
   - Accept a single line of text entered by the user.  
   - Trim leading/trailing spaces before processing.  
   - Treat any sequence of one or more whitespace characters (space, tab, newline) as a separator.  

2. **Processing**  
   - Split the cleaned sentence on whitespace to identify individual tokens.  
   - Exclude empty tokens that may result from consecutive separators.  
   - Count each remaining token as one word, regardless of punctuation attached.  

3. **Output**  
   - Display the total word count as an integer.  
   - Optionally show a brief message, e.g., “Word count: X”.  

4. **Validation**  
   - If the input is empty after trimming, return a count of 0.  
   - No special handling for language‑specific rules; treat all non‑whitespace characters as part of a word.  

5. **User Experience**  
   - Provide a clear prompt for entering the sentence.  
   - Allow the user to repeat the operation without restarting the application (optional).