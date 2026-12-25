# AI Configuration – IDE Workflow Integration

## Assistants in Use
- **GitHub Copilot CLI v1.0.120:** terminal assistant, active.
- **GitHub Copilot extension (VS Code):** pending activation.
- **Copilot Chat:** built into VS Code, depends on the extension above.

## Configuration File
- File: `copilot-settings.json`, located in the project root (`ide_workflow_integration`).
- Purpose: defines language-specific rules and the AI workflows used in this project.
- Note: Copilot does not read this file automatically. It serves as the project's written standard, and the rules are applied by including them in Copilot Chat prompts or by following them manually.

## Language-Specific Rules

### JavaScript (Node.js 14, Express)
- Style guide: Airbnb
- Semicolons required, single quotes
- Test framework: Jest
- Use async/await, validate request bodies, never log secrets

### Python (3.8)
- Style guide: Black, maximum line length 88
- Type hints required on public functions
- Test framework: pytest
- Use f-strings, avoid features newer than Python 3.8

## Specialized Workflows

| Workflow | Purpose | Output |
|----------|---------|--------|
| Code review | Find security, performance, and input validation issues | Inline comments with severity |
| Doc generator | Update `README.md` and `api_specification.yaml` | Markdown sections, no code changes |
| Test generator | Create Jest or pytest tests | Tests targeting 80% coverage |

All workflows are triggered manually for now.

## How to Use the Code Review Workflow
1. Open the file to review in VS Code.
2. In Copilot Chat (`Ctrl+Alt+I`), type: "Review this file using the code review rules in copilot-settings.json, focusing on security, performance, and input validation."
3. Check each suggestion before applying it.

## Verification
- [ ] `copilot-settings.json` is in the project root
- [ ] Copilot Chat responds to a test prompt that references the rules
- [ ] Code review workflow tested on one file
