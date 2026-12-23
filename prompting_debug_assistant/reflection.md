# Reflection on AI-Assisted Debugging
 
## Introduction
I used an AI assistant on six  bugs in Python, JavaScript and C. For each one I gave it the buggy file and its error, asked for a root cause, and tested every suggested fix against the original inputs.
 
## AI Strengths
The AI got the clear, local bugs right on the first try. For bug 1 it explained that `len(items) - n - 1` starts one position too far left, and that with n = 5 the index becomes -1, which Python reads as the last element. It also caught the missing colon and parenthesis in bug 2, the `&&`/`||` precedence in bug 3, and the unchecked `user.address` in bug 4. It offered alternative fixes to test.
 
## AI Weaknesses
The AI's fixes were not always complete. Its bug 1 fix fails when n is bigger than the list. Its own test showed this, and the log lists it as a limitation, but the suggestion was never built for that case. My log also said bug 2's fix printed a result, but the file only runs assertions, and a review caught it. Bug 5 was the hardest for me to follow. The diagnosis was correct, but I took the longest to understand why the list was shared, and the AI never addressed whether the fix should change the caller's list.
 
## Human Role
The most important decision was choosing between two valid fixes for bug 5. Both `tags=None` and copying the list work, and the right one depends on whether the caller's list should change. I kept the minimal fix, which still appends to the caller's list. For bug 4 the optional chaining fix worked on Node 22, but the course uses an older Node, so I used the ternary form. For bug 6 a grader found that the n = 0 case was documented but never run, so I changed `main` to run it. A garbled paste also corrupted `bug1.py`, and I had to catch it.
 
## Conclusion
I trusted the AI moderately and tested every suggestion. It was fastest at finding causes and proposing candidate fixes. It was unreliable on edge cases, on claims about output, and on choices that depend on project requirements. Testing with empty and boundary inputs caught every problem it missed. The diagnosis was faster, but the whole process took longer, because setup, moving files between Windows and WSL, and checking claims cost more time. For me, AI works best as a fast source of hypotheses. I still have to run the code and decide what correct behavior means.
 