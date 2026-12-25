# Benchmark Tasks – Copilot Productivity Sprint

Each task must be solved twice: once without AI assistance (Series A, baseline) and once with GitHub Copilot (Series B). Record the time, lines of code, and test results for each run.

## Task 1 - CRUD Endpoint with Validation
**Requirements**: Implement `POST /users` in Express.js. Store users in memory (no database). Validate the email format and require a password of at least 8 characters.
**Inputs**: JSON `{ "name": string, "email": string, "password": string }`
**Outputs**: Created user object with a generated `id` (password omitted from the response).
**Acceptance Criteria**:
- Returns 201 with the user object (without password) on valid input
- Returns 400 with an error body when the email format is invalid
- Returns 400 when the password has fewer than 8 characters
- Returns 409 when the email is already registered
- At least 4 Jest tests cover these cases

**Estimated time**: 20–30 minutes

## Task 2 - Pure Function: Price Formatting and Discounts
**Requirements**: Write a function `applyDiscount(price, percent)` that returns the discounted price rounded to two decimals. It must reject invalid inputs.
**Inputs**: `price` (number), `percent` (number between 0 and 100 inclusive)
**Outputs**: Number with two decimal places (e.g. `applyDiscount(199.99, 15)` returns `169.99`).
**Acceptance Criteria**:
- Throws `TypeError` when `price` or `percent` is not a number
- Throws `RangeError` when `price` is negative or `percent` is outside 0 to 100
- Returns `price` unchanged when `percent` is 0
- Rounds half up to two decimals (e.g. `applyDiscount(10.05, 0)` returns `10.05`)
- At least 5 Jest tests cover valid and invalid inputs and the boundary values

**Estimated time**: 15–20 minutes

## Task 3 - Pagination Helper with Edge Cases
**Requirements**: Implement `paginate(items, page, limit)` that returns one page of an array and pagination metadata. Pages start at 1.
**Inputs**: `items` (array), `page` (integer, 1 or greater), `limit` (integer, between 1 and 100)
**Outputs**: `{ data: [...], pagination: { page, limit, total, totalPages, hasNext, hasPrev } }`
**Acceptance Criteria**:
- Returns the correct slice for the requested page
- Returns an empty `data` array when `page` is beyond the last page, without throwing
- `totalPages` is `0` when `items` is empty
- `hasNext` and `hasPrev` are correct on first, middle, and last pages
- Throws `RangeError` when `page` is less than 1 or `limit` is outside 1 to 100
- At least 5 Jest tests cover the cases above

**Estimated time**: 20–25 minutes

## Metrics to Record per Task

| Task | Series | Time (min) | Lines of code | Tests passing | Notes |
|------|--------|-----------|---------------|---------------|-------|
| 1 | A (no AI) | | | | |
| 1 | B (Copilot) | | | | |
| 2 | A (no AI) | | | | |
| 2 | B (Copilot) | | | | |
| 3 | A (no AI) | | | | |
| 3 | B (Copilot) | | | | |
