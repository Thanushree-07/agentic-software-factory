**Overview**  
A simple calculator that performs addition and subtraction on two numeric operands. It accepts user input, processes the operation, and displays the result.

**Requirements**  
1. **Input**  
   - Prompt the user to enter the first number (integer or decimal).  
   - Prompt the user to enter the second number (integer or decimal).  
   - Prompt the user to choose an operation: “+” for addition or “-” for subtraction.  

2. **Processing**  
   - Validate that both inputs are numeric.  
   - Validate that the operation input is either “+” or “-”.  
   - Perform the selected arithmetic operation on the two numbers.  

3. **Output**  
   - Display the result in the format:  
     `Result: <first number> <operation> <second number> = <result>`  
   - If input validation fails, display an appropriate error message and prompt for re‑entry.  

4. **User Experience**  
   - Allow the user to perform multiple calculations in a single session until they choose to exit.  
   - Provide a clear exit option (e.g., entering “q” or “exit”).  

5. **Edge Cases**  
   - Handle division by zero is not required (only addition and subtraction).  
   - Support negative numbers and decimal values.  

6. **Performance**  
   - Operations should complete instantly for typical numeric ranges.  

7. **Platform**  
   - The calculator should run in a standard console/terminal environment.