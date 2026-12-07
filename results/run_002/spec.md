**Overview**  
Create a simple utility that converts temperatures between Celsius and Fahrenheit. The tool should accept a numeric temperature value and a unit indicator, then return the equivalent temperature in the opposite unit.

**Requirements**  
1. **Input**  
   - Numeric temperature value (integer or decimal).  
   - Unit specifier: either “C” for Celsius or “F” for Fahrenheit.  
   - Validation to ensure the value is a real number and the unit is one of the allowed options.  

2. **Processing**  
   - Apply the correct conversion formula based on the provided unit.  
   - Round the result to a reasonable precision (e.g., two decimal places).  

3. **Output**  
   - Converted temperature value.  
   - Corresponding unit of the result (“F” if input was “C”, “C” if input was “F”).  
   - Clear message format, e.g., “25 °C = 77 °F”.  

4. **Error Handling**  
   - Return an informative error message for invalid numeric input or unsupported unit.  

5. **Usability**  
   - Accept input via a single request (e.g., a form field or command line argument).  
   - Provide the result instantly without requiring additional steps.  