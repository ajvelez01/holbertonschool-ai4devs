## Bug 1 – bug1.py
**Intended Behavior**: Return the last n items of a list.
**Issue Type**: Off-by-one error.
**Notes**: The start index is `len(items) - n - 1`, so it returns n + 1 items. For `[10, 20, 30, 40, 50]` and n = 2 it returns `[30, 40, 50]` instead of `[40, 50]`. For n = 5 the start index is -1, so it returns only `[50]`.

## Bug 2 – bug2.py
**Intended Behavior**: Return the average of the positive numbers in a list, or 0 if there are none.
**Issue Type**: Syntax error.
**Notes**: The `def` line is missing its colon, and the `sum(positives` call is missing its closing parenthesis. Python stops at the first error and does not run the script.

## Bug 3 – bug3.js
**Intended Behavior**: Return true when a year is a leap year (divisible by 4, except century years, which must be divisible by 400).
**Issue Type**: Logic error (wrong operator grouping).
**Notes**: The last term `year % 400` returns a number, not a boolean. For 1900 it returns 300 (truthy) instead of false. For 2000 it returns 0 (falsy) instead of true.

## Bug 4 – bug4.js
**Intended Behavior**: Return the uppercase city of a user, or "UNKNOWN" when the user has no address.
**Issue Type**: Runtime exception (TypeError).
**Notes**: The function never checks whether `user.address` exists. For the user "Luis" it throws `TypeError: Cannot read properties of undefined (reading 'city')`.

## Bug 5 – bug5.py
**Intended Behavior**: `add_tag` should return a new list with only the given tag when no list is passed, and `build_report` should give each report its own tags.
**Issue Type**: Misuse of data types (mutable default argument).
**Notes**: `tags=[]` is created once and shared by every call. The reports share the same list, and the call `add_tag('urgent')` returns `['report', 'urgent']` instead of `['urgent']`.

## Bug 6 – bug6.c
**Intended Behavior**: Print the squares of the first n numbers (0, 1, 4, 9, 16 for n = 5).
**Issue Type**: Off-by-one error with out-of-bounds write.
**Notes**: The first loop uses `i <= n`, so it writes `squares[5]` into an array of 5 elements. That is undefined behavior: the program may print the right values, crash, or corrupt memory.
