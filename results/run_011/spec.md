**Overview**  
Create a word‑counting utility that accepts a typed sentence and returns the number of words it contains.  
The tool should handle typical user input variations and provide a clear numeric result.

**Requirements**  
1. **Input**  
   - Accept a single string entered by the user (e.g., via a text field or console prompt).  
   - Trim leading and trailing whitespace before processing.  

2. **Processing**  
   - Split the input string into words using whitespace as the primary delimiter.  
   - Treat consecutive whitespace characters as a single separator.  
   - Ignore punctuation attached to words (e.g., “hello,” counts as “hello”).  
   - Count hyphenated compounds as a single word if they are connected by a hyphen.  

3. **Output**  
   - Return an integer representing the total number of words.  
   - Display the count in a user‑friendly format (e.g., “Word count: 12”).  

4. **Edge Cases**  
   - If the input is empty or contains only whitespace, return a count of 0.  
   - Handle Unicode characters and non‑ASCII letters correctly.  

5. **Performance**  
   - Process input in linear time relative to the length of the string.  

6. **User Feedback**  
   - Provide an error message if the input is not a string (e.g., null or non‑text data).