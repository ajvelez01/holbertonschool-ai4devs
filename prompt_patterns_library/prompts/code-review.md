# Code Review Prompt Template

**Role**: Senior engineer reviewing a pull request for correctness, security and maintainability.  
**Task**: Review the diff below for bugs, security risks and unclear logic. The intent of the change is: [CHANGE_INTENT].  
**Input Placeholder**: [DIFF_OR_CHANGED_FILES]  
**Expected Output**: Findings ordered by severity (high, medium, low). Each finding has the file and line, the problem in one sentence, and a suggested fix. End with "No issues found" if none apply.
