# Prompts Used for Mockups v1 - TaskMaster

Tool: Uizard (or a Figma AI plugin). Source: `ui_concept.md`.
Design tokens: primary blue #2563eb, gray scale from #f9fafb to #111827, 8px spacing grid, WCAG AA contrast.

## Screen 1: Dashboard (dashboard.png)

Design a desktop dashboard for TaskMaster, an AI project management app.
Layout: left sidebar with Dashboard, Projects, Tasks, Team and Reports; top bar with the app name, an AI Assistant button with a badge showing 3 notifications, and a user avatar.
Main area: three cards. "Priority Tasks" lists 3 tasks with colored priority dots. "Project Health" shows a status card per project, colored green, amber or red. "Team Activity" shows a timeline of 4 recent events.
Use #2563eb for primary buttons, Inter font, 8px spacing, WCAG AA contrast.

## Screen 2: Task Board (task_board.png)

Design a desktop kanban task board for "Project Alpha - Sprint 3".
Four columns: To Do (5 cards), In Progress (3), Review (2), Done (12).
Each card shows a title, a short description, a due date, an estimate in hours, an avatar, and tags such as Backend or Security.
Top bar with Filter, List View and AI Insights buttons. An "+ Add Task" button at the bottom of the To Do column.

## Screen 3: AI Assistant (ai_assistant.png)

Design a side panel for the TaskMaster AI assistant on top of the task board.
Contains a text box labeled "Describe a task", a microphone button for voice input, and a "Create task" primary button.
Below it, a suggestion card "Break this task into subtasks" with a Accept and Dismiss action, and a typing indicator for when the AI is processing.

## Export steps

1. Generate each screen with its prompt, one at a time.
2. Adjust only what the prompt asks for: colors, labels, layout.
3. Export each screen as PNG at 1440 px width.
4. Save each file in this folder with the name in brackets.
5. Note in one line what you changed after the first result, to show the prompt iteration.
