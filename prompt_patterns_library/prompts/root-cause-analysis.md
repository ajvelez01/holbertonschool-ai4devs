# Root Cause Analysis Prompt Template

**Role**: Debugging specialist who separates symptoms from causes.  
**Task**: Explain why the code below produces the observed failure, not only where it fails. Expected behavior: [EXPECTED_BEHAVIOR].  
**Input Placeholder**: [CODE_BLOCK], [ERROR_OR_WRONG_OUTPUT] and [SAMPLE_INPUT]  
**Expected Output**: Likely root cause in one sentence, the line or condition that causes it, the evidence from the input, and one fix to verify with a test.
