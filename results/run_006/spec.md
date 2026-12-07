**Overview**  
Create a simple utility that converts temperatures between Celsius and Fahrenheit.  
The tool should accept a numeric temperature and a direction flag, then return the converted value.

**Requirements**

1. **Input Specification**  
   - Temperature value (numeric, can be integer or decimal).  
   - Conversion direction flag (`CtoF` or `FtoC`).  

2. **Output Specification**  
   - Converted temperature value (numeric, rounded to two decimal places).  
   - Indication of the target unit (°C or °F).  

3. **Functional Behavior**  
   - Apply the formula `F = C × 9/5 + 32` for Celsius‑to‑Fahrenheit.  
   - Apply the formula `C = (F – 32) × 5/9` for Fahrenheit‑to‑Celsius.  

4. **Validation**  
   - Reject non‑numeric temperature inputs with an appropriate error message.  
   - Reject missing or invalid direction flags with an appropriate error message.  

5. **User Interaction**  
   - Provide a clear prompt for entering the temperature and selecting the conversion direction.  
   - Display the result in a readable format, e.g., “25.00 °C = 77.00 °F”.  

6. **Edge Cases**  
   - Correctly handle extreme temperatures (e.g., absolute zero).  
   - Preserve sign for negative temperatures.  