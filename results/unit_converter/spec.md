**Overview**  
Create a simple conversion tool that transforms distances from kilometers to miles and weights from kilograms to pounds. The tool should accept user input, perform the conversion, and display the results clearly.  

**Requirements**  
1. **Input**  
   - Accept a numeric value for distance in kilometers.  
   - Accept a numeric value for weight in kilograms.  
   - Validate that inputs are positive numbers; reject non‑numeric or negative entries with an error message.  

2. **Processing**  
   - Convert kilometers to miles using the factor 1 km ≈ 0.621371 mi.  
   - Convert kilograms to pounds using the factor 1 kg ≈ 2.20462 lb.  

3. **Output**  
   - Display the converted distance in miles, rounded to a reasonable precision (e.g., 2 decimal places).  
   - Display the converted weight in pounds, rounded similarly.  
   - Show clear labels (e.g., “Miles:” and “Pounds:”) alongside the results.  

4. **User Interaction**  
   - Provide a way to repeat conversions without restarting the application (e.g., a “Convert another value” prompt).  
   - Include an option to exit the tool gracefully.  

5. **Error Handling**  
   - Show descriptive error messages for invalid inputs and allow the user to re‑enter values.  

6. **Usability**  
   - Keep the interface simple and text‑based (command‑line or dialog box) with minimal steps to complete a conversion.