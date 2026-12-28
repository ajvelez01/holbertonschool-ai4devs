# Prompt Use Cases

## Code Quality
- **Refactoring**
  - **Goal**: Improve readability and reduce duplication without changing behavior
  - **Input**: Source function in [LANGUAGE] and the list of tests that must keep passing
  - **Output**: Refactored code plus a short list of the changes made

- **Style Enforcement**
  - **Goal**: Enforce consistent naming, formatting and project conventions
  - **Input**: Code block and the style guide or linter rules in use
  - **Output**: Rewritten code with consistent style and a list of renamed identifiers

- **Code Review**
  - **Goal**: Find bugs, security risks and unclear logic before a pull request is merged
  - **Input**: Diff or changed files and the intent of the change
  - **Output**: Findings ordered by severity, each with a line reference and a suggested fix

## Debugging
- **Root Cause Analysis**
  - **Goal**: Explain why a failure happens, not only where it appears
  - **Input**: Failing code, the exact error message or wrong output, and the expected behavior
  - **Output**: Likely root cause, the evidence for it, and a fix to test

- **Minimal Reproduction**
  - **Goal**: Reduce a failing program to the smallest input and code that still fail
  - **Input**: Full failing script and the error it produces
  - **Output**: Reduced snippet, the steps to run it, and the input that triggers the failure

- **Error Message Translation**
  - **Goal**: Understand compiler, runtime or stack trace messages in plain language
  - **Input**: Full error text, stack trace and the line of code it points to
  - **Output**: Plain explanation of the error, the most common causes, and one check for each cause

## Documentation
- **Docstring Generation**
  - **Goal**: Document functions so their purpose, arguments and return values are clear
  - **Input**: Function source and the docstring style required by the project
  - **Output**: Docstrings in that style, with no change to the code

- **README Update**
  - **Goal**: Keep setup and usage instructions accurate after a code change
  - **Input**: Current README, the list of changed files and the new behavior
  - **Output**: Updated README sections with only the lines that changed

- **Changelog Entry**
  - **Goal**: Summarize a change for users in a consistent format
  - **Input**: Commit messages or diff for the release
  - **Output**: Changelog entry grouped into added, changed and fixed items

## Testing
- **Unit Test Generation**
  - **Goal**: Create tests that cover the normal cases of a function
  - **Input**: Function source, its expected behavior and the test framework in use
  - **Output**: Test file with one test per behavior and the expected value for each

- **Edge Case Discovery**
  - **Goal**: Find inputs that break the code, such as empty, zero, negative or very large values
  - **Input**: Function source and its valid input types
  - **Output**: List of edge-case inputs, the expected result for each, and a test for each

- **Test Failure Triage**
  - **Goal**: Decide whether a failing test reveals a code bug or a wrong test
  - **Input**: Test code, the failure output and the specification it checks
  - **Output**: Verdict for each failure with the reason and the next step
