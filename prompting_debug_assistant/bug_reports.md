# Bug Reports – prompting_debug_assistant
 
Six buggy snippets were analyzed with an AI assistant (expert prompt template 1, Error Analysis and Root Cause Investigation). Each fix was tested and saved as a new file in bug_fixes. The original files in bug_snippets were not modified. Labels: [AI] marks the suggestion from the AI assistant; [Manual] marks changes made by the student.
 
## Bug Report – bug1.py
- **File**: bug1.py (fixed version: bug_fixes/bug1_fixed.py)
- **Summary**: The function last_n returns one element too many, and returns only the last element when n equals the list length.
- **Root Cause**: The start index subtracted one extra position (len - n - 1), so the slice began one element too early. When n equals the list length, the index becomes -1, which Python reads as the last element.
- **Resolution**: [AI] Change the start index to len - n. [Manual] No change to the suggested code. Tests added for n = 0, 2, 3, 5 and an empty list, all passing.
- **Limitation**: n greater than the list length is not handled and is not tested.
- **Lesson Learned**: Test the boundary values (n = 0 and n = length) first, and work out the index by hand before running the code.
 
## Bug Report – bug2.py
- **File**: bug2.py (fixed version: bug_fixes/bug2_fixed.py)
- **Summary**: The script does not run; Python reports a SyntaxError.
- **Root Cause**: The def line has no colon at the end, and the sum call has no closing parenthesis. Python reports only the first error, so the second one appears after the first is fixed.
- **Resolution**: [AI] Add the missing colon and the missing parenthesis. [Manual] None. Tests added for a mixed list, a list with no positives, an empty list and a single value; all passing.
- **Lesson Learned**: Fix syntax errors from the top of the output down, and rerun after each fix, because a later error can appear only after the first one is gone.
 
## Bug Report – bug3.js
- **File**: bug3.js (fixed version: bug_fixes/bug3_fixed.js)
- **Summary**: isLeapYear returns numbers instead of booleans, and returns the wrong result for century years such as 2000.
- **Root Cause**: The && operator binds more tightly than ||, so the expression is evaluated as (divisible by 4 and not by 100) or (year modulo 400). The last term is a number, and a result of 0 is falsy, which makes 2000 come out false.
- **Resolution**: [AI] Group the first two conditions and compare the last one with 0, giving a boolean result. [Manual] Chose the first of two equivalent forms the AI offered, because it is closer to the original code. Six years tested with strict equality, so the result must be a boolean.
- **Lesson Learned**: Check operator precedence when a condition mixes && and ||, and compare to a value explicitly (=== 0) instead of relying on truthiness.
 
## Bug Report – bug4.js
- **File**: bug4.js (fixed version: bug_fixes/bug4_fixed.js)
- **Summary**: The script stops with a TypeError when a user has no address.
- **Root Cause**: The function reads the city property from user.address without checking that the address exists.
- **Resolution**: [AI] Return "UNKNOWN" when user.address is missing, using a conditional expression. [Manual] Chose the conditional form instead of the optional chaining form the AI also offered, because the course runs on Node 14 and the test ran on Node 22. Three users tested, all passing.
- **Limitation**: A user whose address has no city still throws a TypeError. This case is outside the intended behavior and was not changed.
- **Lesson Learned**: Check each level of nested data before reading from it, and remember that a missing field can be at any level.
 
## Bug Report – bug5.py
- **File**: bug5.py (fixed version: bug_fixes/bug5_fixed.py)
- **Summary**: Tags accumulate across calls, so reports share one list and add_tag('urgent') returns the earlier tag as well.
- **Root Cause**: The default argument tags=[] is created once, when the function is defined, and every call without a list reuses it.
- **Resolution**: [AI] Use tags=None and create a new list inside the function when none is given. [Manual] Chose this version over the AI's alternative, which copies every list passed in. As a result, a list passed by the caller is still updated, which keeps the original behavior. Added assertions that the two reports do not share a list and that a passed list is still updated.
- **Lesson Learned**: Never use a mutable value such as a list or dictionary as a default argument. Use None and create the object inside the function.
 
## Bug Report – bug6.c
- **File**: bug6.c (fixed version: bug_fixes/bug6_fixed.c)
- **Summary**: print_squares writes past the end of its five-element array when n is 5.
- **Root Cause**: The first loop uses i <= n, so it runs one extra time and writes squares[5] into an array whose valid indexes are 0 to 4. This is undefined behavior: the output may look correct while memory is corrupted.
- **Resolution**: [AI] Change the loop condition to i < n. [Manual] Chose this over the alternative of sizing the array with n, which needs C99. Changed main so it also calls print_squares(0) before print_squares(5), so the executable tests the empty case too. The output and AddressSanitizer run confirm both cases.
- **Lesson Learned**: Off-by-one errors with <= and < are easy to miss, because they may not crash. Use AddressSanitizer to find out-of-bounds writes, and test the smallest and largest valid inputs.