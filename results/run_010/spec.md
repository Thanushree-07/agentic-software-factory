**Overview**  
Create a simple utility that receives a user‑typed sentence and returns the total number of words it contains.  
The tool should handle typical punctuation and whitespace variations gracefully.  

**Requirements**  

1. **Input**  
   - Accept a single line of text entered by the user.  
   - Trim leading/trailing whitespace before processing.  

2. **Processing**  
   - Split the sentence on spaces and standard punctuation marks (e.g., commas, periods, exclamation points).  
   - Ignore empty tokens resulting from multiple consecutive spaces or punctuation.  

3. **Output**  
   - Display the count of valid word tokens as an integer.  
   - Provide a clear label, e.g., “Word count: 7”.  

4. **Validation**  
   - If the input is empty after trimming, return a count of 0.  
   - No special characters or numbers need separate handling; they are counted as words if separated by spaces.  

5. **User Experience**  
   - Prompt the user with a concise message, such as “Enter a sentence:”.  
   - Allow the user to repeat the operation without restarting the application (optional).  