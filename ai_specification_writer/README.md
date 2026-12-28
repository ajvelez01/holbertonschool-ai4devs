# AI Specification Writer

A step-by-step guide to turning a product idea into a complete specification package with AI assistance. The example product is CarpoolConnect, a corporate carpooling platform. Each task produces one Markdown file, and all files live in this folder.

## Folder structure

```
ai_specification_writer/
├── README.md              # this guide
├── product_idea.md        # task 0: vision, users and key features
├── user_stories.md        # task 1: user stories with acceptance criteria
└── ...                    # later tasks are added here
```

## Before you start

1. Read the product description in the concept pages and in the CarpoolConnect brief.
2. Keep the course example format open next to you. Your file must follow it.
3. Use one AI assistant for the whole project, so the outputs stay consistent.

## Task 0: Define the product idea

**Output**: `product_idea.md`

**Steps**:
1. Choose the product. This project uses CarpoolConnect.
2. Ask the AI for a structured description with three parts: vision, users and needs, key features and differentiators.
3. Compare each part with the brief. Remove anything the brief does not support.
4. Save the file in this folder.

**Example prompt** (replace the bracketed text):

```text
Act as a product manager with 5 years of experience in corporate software.
Write a product idea for [PRODUCT NAME], based only on this brief: [BRIEF TEXT].
Include: a vision statement, primary users with their needs, five key features,
and two differentiators. Use Markdown headings: Vision, Users, Key Features,
Differentiators. Keep it under 300 words. Do not invent features that the brief does not mention.
```

**Example output** (first lines of `product_idea.md`):

```markdown
# Product Idea

## Vision
Enable companies to cut their carbon footprint and employee commuting costs
through intelligent carpool matching.

## Users
- **Corporate employees**: want cheaper, social daily commutes.
```

## Task 1: Generate user stories

**Output**: `user_stories.md`

**Steps**:
1. Ask the AI for 8 to 12 user stories based on `product_idea.md`.
2. Check that each story has a role, a goal, a benefit, two or three acceptance criteria, and a priority (MVP, High, Medium or Low).
3. Check that each story can be finished within one sprint. Split any story that is too large.
4. Replace vague words such as "fast" or "easy" with numbers, for example "within 2 seconds".
5. Save the file in this folder.

**Example story** (from `user_stories.md`):

```markdown
### User Story 1
As a corporate employee, I want to find colleagues with similar commute routes
and schedules, so that I can share rides and reduce my costs.

**Acceptance Criteria**:
- The system matches users whose routes are within 2 miles of each other.
- Matches include employees whose schedules differ by up to 30 minutes.
- Each match returns within 2 seconds.

**Priority**: MVP
```

**Why this works**: the role is a specific person, the goal does not describe the implementation, and each criterion can be tested with a yes or no answer.

## Checking your work

Before committing, check each file:

- Every story has the four parts: role, goal, benefit and criteria.
- Every criterion can be tested. Ask: "Could I write a test that passes or fails?"
- No number is missing from the brief. If you need a number, take it from the brief.
- The file follows the course example format.

## Committing a task

Run these commands from the repository root:

```bash
cd "/mnt/c/Users/semil/ai4devs repo/holbertonschool-ai4devs"
git add ai_specification_writer/<file>.md
git status
git commit -m "ai_specification_writer: task <number>"
git push
```

Replace `<file>` and `<number>`. Check `git status` before committing.

## Tools

- [Atlassian guide to user stories](https://www.atlassian.com/agile/project-management/user-stories): the format "As a [persona], I [want to], [so that]", and the advice to keep each story within one sprint.
- [Mermaid](https://mermaid.js.org/): diagrams written as plain text. The syntax guide lists flowchart, sequence and entity relationship diagrams. Use it for diagrams in later tasks.
