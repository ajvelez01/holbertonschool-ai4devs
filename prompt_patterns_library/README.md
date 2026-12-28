# Prompt Patterns Library

A set of reusable prompt templates for AI-assisted coding: code quality, debugging, documentation and testing. Each template has the same four fields, so you can fill it in quickly and get a predictable answer.

## Folder structure

```
prompt_patterns_library/
├── prompt_use_cases.md      # 12 use cases in 4 categories
├── prompts/                 # one template per use case
│   ├── refactoring.md
│   ├── code-review.md
│   └── ...                  # 12 files in total
└── tests/
    └── check_prompts.py     # checks that every template is complete
```

## Template fields

Every template has four fields:

- **Role**: who the AI should act as, with years of experience and a mindset. Follows the Role-Based pattern.
- **Task**: the objective, plus `Must include` and `Must avoid` constraints. Follows the Constraint-Based pattern.
- **Input Placeholder**: the names of the values you must replace, such as `[CODE_BLOCK]`.
- **Expected Output**: the `Format`, the `Length` and the `Validation` criteria used to judge the answer.

## How to use a template

1. Open the template for your task, for example `prompts/refactoring.md`.
2. Replace every value in brackets with your own content. Leave no `[...]` in the prompt.
3. Copy the prompt into your AI tool.
4. Check the answer against `Expected Output`: format, length and validation.
5. If the answer fails, change only the `Must avoid` line or the validation line, then run it again. Changing one thing at a time shows what made the difference.

## Example 1: Refactoring

Input code, which is a valid but slow way to sum a list:

```python
def total(items):
    t = 0
    for i in range(len(items)):
        t = t + items[i]
    return t
```

Filled template (the `[CODE_BLOCK]` placeholder replaced by the code above):

```text
Act as a Senior Python Developer with 5 years of experience in code maintenance...
Your task is to refactor the given code for clarity and performance. Must keep
the function signature and all current behavior...
Code: <the function above>
Format: refactored code, then a bullet list with each change and its reason.
Validation: all existing tests still pass, no public signature changed.
```

Expected result: `return sum(items)` plus a note that `sum` replaces the loop. Check it by running `total([1, 2, 3])` before and after. Both must return `6`.

## Example 2: Unit test generation

Function to test:

```javascript
function add(a, b) {
  return a + b;
}
```

Filled template: `[FUNCTION_SOURCE]` replaced by the function, and `[TEST_FRAMEWORK]` replaced by `node:test`.

Expected result: a test file with one test per behavior. Run it with:

```bash
node --test
```

Validation: all tests pass, and a test fails if you change `a + b` to `a - b`. That second check proves the tests are useful.

## Checking the templates

Run the checker from this folder:

```bash
python3 -I tests/check_prompts.py
```

It checks that each template has the four fields, the Role-Based and Constraint-Based wording, the Format, Length and Validation lines, and that no placeholder is left unresolved after filling. It must end with `12 of 12 templates passed`.

The checker does not test the AI's answer. Check that yourself with step 4 above.

## Tips for efficient use

- Fill in `Must avoid` with the mistakes you have seen before. This prevents repeated corrections.
- Keep the `Length` line. Short limits make answers faster to review.
- Paste only the code the task needs, not the whole project.
- Reuse the same template in new chats instead of rewriting the prompt.

## Use cases

| Category | Use case | Template |
|---|---|---|
| Code Quality | Refactoring | `prompts/refactoring.md` |
| Code Quality | Style Enforcement | `prompts/style-enforcement.md` |
| Code Quality | Code Review | `prompts/code-review.md` |
| Debugging | Root Cause Analysis | `prompts/root-cause-analysis.md` |
| Debugging | Minimal Reproduction | `prompts/minimal-reproduction.md` |
| Debugging | Error Message Translation | `prompts/error-message-translation.md` |
| Documentation | Docstring Generation | `prompts/docstring-generation.md` |
| Documentation | README Update | `prompts/readme-update.md` |
| Documentation | Changelog Entry | `prompts/changelog-entry.md` |
| Testing | Unit Test Generation | `prompts/unit-test-generation.md` |
| Testing | Edge Case Discovery | `prompts/edge-case-discovery.md` |
| Testing | Test Failure Triage | `prompts/test-failure-triage.md` |
