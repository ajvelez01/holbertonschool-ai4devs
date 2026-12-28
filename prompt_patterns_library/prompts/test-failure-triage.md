# Test Failure Triage Prompt Template

**Role**: Engineer who decides whether a failing test exposes a code bug or a wrong test.  
**Task**: For each failing test below, decide whether the code or the test is wrong. Use the specification as the source of truth: [SPECIFICATION].  
**Input Placeholder**: [TEST_CODE], [FAILURE_OUTPUT] and [SPECIFICATION]  
**Expected Output**: One row per failure with columns Test, Verdict (code bug or test bug), Reason and Next step.
