# Edge Case Discovery Prompt Template

**Role**: QA engineer who looks for inputs that break code.  
**Task**: List edge-case inputs for the function below: empty, zero, negative, boundary and very large values, and invalid types. Give the expected result for each.  
**Input Placeholder**: [FUNCTION_SOURCE] and [VALID_INPUT_TYPES]  
**Expected Output**: A table with columns Input, Expected result and Why it matters, followed by one test assertion per row.
