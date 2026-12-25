# Setup Notes – Copilot Productivity Sprint

## Environment Summary

| Item | Version / Value |
|------|-----------------|
| Operating system | Windows 11 with WSL (Linux distribution running on WSL) |
| IDE | Visual Studio Code 1.151.0 (commit b0a88f1ae0e77a6c2f8c67a67ff4f514ab307a97, x64) |
| AI assistant | GitHub Copilot CLI v1.0.120 (terminal, running and connected to 2 MCP servers) |
| GitHub Copilot extension (VS Code) | Disabled at time of setup; pending activation [fill in version once enabled] |
| Copilot Chat | Built into VS Code; activation pending with the extension above |
| Node.js | v14.21.3 |
| npm | 6.14.18 |
| Git | 2.25.1 |
| Python (optional) | Not available as `python`; `python3` 3.8.10 |
| Testing framework | Jest [fill in version] |

## Extensions Installed

- GitHub Copilot
- GitHub Copilot Chat
- Prettier (code formatting)
- ESLint (code quality)
- Thunder Client or Postman (API testing)
- GitLens (Git integration)
- WakaTime (optional, time tracking)

## Setup Steps

1. Install Visual Studio Code from the official website.
2. Open the Extensions view (`Ctrl+Shift+X` on Windows/Linux, `Cmd+Shift+X` on macOS).
3. Install **GitHub Copilot** and **GitHub Copilot Chat**.
4. Sign in with a GitHub account that has an active Copilot subscription or trial. Accept the VS Code prompt to authorize the extension.
5. Confirm Copilot is active: the Copilot icon appears in the status bar and inline suggestions appear while typing.
6. Install the supporting extensions listed above.
7. Clone the repository `holbertonschool-ai4devs` and open the `copilot_productivity_sprint` directory in VS Code.
8. Confirm Git is configured with `git config user.name` and `git config user.email`.
9. Run a quick test: create a small function in a scratch file and check that Copilot suggests completions.

## Verification

- [ ] Copilot icon visible in the status bar and signed in
- [ ] Inline suggestions appear while typing
- [ ] Copilot Chat opens and answers a test question
- [ ] Git commits work from the VS Code terminal

## Known Issues and Notes

- [fill in any problems and how they were solved]

## Commands to Get Version Numbers

Run these in the VS Code terminal and copy the results into the table above:

```
code --version
git --version
node --version
npm --version
python3 --version
```

## Version Notes

- Node.js v14 is past its end-of-life. Newer Jest and tooling versions may require a more recent Node.js. Consider upgrading before installing the testing framework.
- Copilot and Copilot Chat versions can be checked in the Extensions view of VS Code.