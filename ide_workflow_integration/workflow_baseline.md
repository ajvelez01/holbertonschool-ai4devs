# Workflow Baseline

## Current IDE Setup
- Operating system: Windows 11 with WSL (Linux distribution)
- IDE: Visual Studio Code 1.151.0 (x64), used from WSL
- AI assistant: GitHub Copilot CLI v1.0.120 (terminal, active). The GitHub Copilot extension in VS Code was disabled at setup and is pending activation. Copilot Chat is built into VS Code.
- Runtime and tools: Node.js v14.21.3, npm 6.14.18, Git 2.25.1, Python 3.8.10 (`python3`)
- Planned extensions: Prettier, ESLint, Thunder Client or Postman, GitLens, WakaTime (optional)
- Repository: `holbertonschool-ai4devs`, worked on from `/mnt/c/Users/semil/ai4devs repo/holbertonschool-ai4devs`

## Pain Points
- **Extension activation:** GitHub Copilot was disabled in VS Code, and the status was unclear because the Copilot CLI worked in the terminal while the VS Code extension did not. This added setup time before the first task.
- **Environment mismatch:** Extensions installed on Windows do not apply to the WSL environment. Each one has to be installed in the WSL remote as well, which is easy to miss.
- **Outdated runtime:** Node.js v14 is end-of-life, which may block newer versions of Jest and other tooling. Upgrading requires extra time that is not part of the actual work.
- **Command differences:** `python` is not available in WSL; only `python3` works. Scripts and instructions written for `python` need adjustment.
- **Missing CLI tools:** GitHub CLI (`gh`) is not installed, so commits and pushes are done with plain `git`.

## Productivity Metrics

Fill in the values from your own records. Use the same time period for all three metrics.

| Metric | Baseline value | Measurement method |
|--------|----------------|--------------------|
| Average time per task | 120 min | Time from task start to completion, recorded per task |
| Bug fix turnaround | 2.5 h | Time from bug report to fix committed |
| Commits per week | ~22 | Count from `git log --since="1 week ago" --oneline` |

## Notes
- These results depend on excluding code audits from other departments, and on the absence of power outages in the area. Work affected by either factor is not reflected in the metrics above.