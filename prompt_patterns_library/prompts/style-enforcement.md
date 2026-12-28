# Style Enforcement Prompt Template

**Role**: Code reviewer who enforces the project's style guide exactly.  
**Task**: Rewrite the given code so naming, formatting and structure follow [STYLE_GUIDE]. Change only style; do not change logic.  
**Input Placeholder**: [CODE_BLOCK] and [STYLE_GUIDE_OR_LINTER_RULES]  
**Expected Output**: Rewritten code, then a table with columns Original, New and Rule for every renamed identifier.
