AI Debug Log – bug_snippets

Prompt template used for every snippet: 1. Error Analysis & Root Cause Investigation (expert debugging prompts). Each fix was tested by running the buggy file and the candidate fix with the same inputs.
Bug 1 – bug1.py
Prompt Used: Template 1. Issue: "last_n returns the wrong slice: for [10, 20, 30, 40, 50] and n = 2 it returns [30, 40, 50]; for n = 5 it returns [50]."
AI Diagnosis: The start index `len(items) - n - 1` is one position too far left, so the slice includes one extra element. For n = 5 the index becomes -1, which Python reads as the last element, so only `[50]` is returned.
Suggested Fix: `return items[len(items) - n:]`.
Alternative Fixes Tested: `return items[-n:]`.
Fix A (`len(items) - n`): n = 0 returns `[]`, n = 2 returns `[40, 50]`, n = 5 returns the whole list. Fails when n > len (n = 7 returns `[40, 50]`).
Fix B (`-n`): n = 0 returns the whole list, n = 2 and n = 5 are correct, n = 7 returns the whole list.
Result: Fix A is correct for every n from 0 to len(items) and is the one to keep. Fix B fails at n = 0. Neither handles n > len(items).
Bug 2 – bug2.py
Prompt Used: Template 1. Issue: running the script fails with the error below.
```
    def average_positive(numbers)
                                 ^
SyntaxError: expected ':'
```
AI Diagnosis: The `def` line has no colon at the end. The `total = sum(positives` line has no closing parenthesis. Python reports the first error only, so the second one appears after the first is fixed.
Suggested Fix: add `:` after `def average_positive(numbers)` and `)` after `positives`.
Alternative Fixes Tested: None. The syntax has only one valid form.
Result: Fix works. The corrected file prints `4.333333333333333`, the average of 3, 4 and 6.
Bug 3 – bug3.js
Prompt Used: Template 1. Issue: "isLeapYear(1900) returns 300 and isLeapYear(2000) returns 0 instead of booleans."
AI Diagnosis: `&&` has higher precedence than `||`, so the expression is `(A && B) || year % 400`. The last term is a number, not a boolean. For 2000, `year % 400` is 0, which is falsy, so the function returns 0 instead of true.
Suggested Fix: `return (year % 4 === 0 && year % 100 !== 0) || year % 400 === 0;`
Alternative Fixes Tested: `return year % 400 === 0 || (year % 4 === 0 && year % 100 !== 0);`
Result: Both fixes return the same booleans for 1900, 2000, 2023, 2024, 2100 and 2400 (false, true, false, true, false, true). The first fix is closer to the original code and is the one to keep.
Bug 4 – bug4.js
Prompt Used: Template 1. Issue: the script stops with the error below when it reaches the user "Luis", who has no `address`.
```
Ana SAN JUAN
/home/claude/debug/bug_snippets/bug4.js:6
  return user.address.city.toUpperCase();
                      ^

TypeError: Cannot read properties of undefined (reading 'city')
```
AI Diagnosis: `user.address` is `undefined` for "Luis". The function reads `.city` from it without checking first. The intended behavior requires returning "UNKNOWN" for this case.
Suggested Fix: `return user.address ? user.address.city.toUpperCase() : 'UNKNOWN';`
Alternative Fixes Tested: `return user.address?.city?.toUpperCase() ?? 'UNKNOWN';`
Result: Both fixes print `Ana SAN JUAN`, `Luis UNKNOWN` and `Marta PONCE`. Testing used Node 22. Optional chaining (`?.`) and `??` are available from Node 14, but confirm with `node -v` in the course environment before using the second fix.
Bug 5 – bug5.py
Prompt Used: Template 1. Issue: "add_tag('urgent') returns ['report', 'urgent'] instead of ['urgent'], and both reports share the same list."
AI Diagnosis: The default argument `tags=[]` is evaluated once, when the function is defined. Every call that does not pass a list reuses that same list, so the tags accumulate between calls.
Suggested Fix: use `tags=None` and create the list inside the function: `if tags is None: tags = []`.
Alternative Fixes Tested: `tags = list(tags) if tags is not None else []`, which copies any list the caller passes in.
Result: Both fixes print each report with `['report']` and return `['urgent']` for `add_tag('urgent')`. The difference: the first fix still appends to a list the caller passes in, as the original code did. The second fix never changes the caller's list. Either one meets the intended behavior; the first is the minimal change.
Bug 6 – bug6.c
Prompt Used: Template 1. Issue: `print_squares(5)` writes past the end of `squares`, which has 5 elements. AddressSanitizer reports the error below.
```
==536==ERROR: AddressSanitizer: stack-buffer-overflow
WRITE of size 4 at ... in print_squares bug6.c:16
```
AI Diagnosis: The loop condition `i <= n` runs one extra time. With n = 5 the loop writes `squares[5]`, but the valid indexes are 0 to 4. This is undefined behavior: the program may print the right values, crash or corrupt memory.
Suggested Fix: change the loop condition to `i < n`.
Alternative Fixes Tested: declare the array with the size n (`int squares[n];`) and keep `i < n`. This is a variable-length array, which requires C99.
Result: Both versions run without errors under AddressSanitizer and print `0`, `1`, `4`, `9` and `16`. The first fix is the minimal change and is the one to keep.