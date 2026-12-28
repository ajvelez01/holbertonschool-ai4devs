# User Stories

### User Story 1
As a corporate employee, I want to find colleagues with similar commute routes and schedules, so that I can share rides and reduce my costs.

**Acceptance Criteria**:
- The system matches users whose routes are within 2 miles of each other.
- Matches include employees whose schedules differ by up to 30 minutes.
- Each match returns within 2 seconds.

**Priority**: MVP

### User Story 2
As a corporate employee, I want to see a compatibility score for each match, so that I can choose the best carpool partner.

**Acceptance Criteria**:
- Each match shows a score from 0 to 100.
- Matches are sorted from highest to lowest score.
- The list updates when my schedule changes.

**Priority**: High

### User Story 3
As an IT administrator, I want employees to sign in with our corporate identity provider, so that they do not need a separate password.

**Acceptance Criteria**:
- Login works with Active Directory, Okta and Azure AD.
- A user who is not signed in is redirected to the corporate login page.
- Failed logins are recorded in the audit log.

**Priority**: MVP

### User Story 4
As an IT administrator, I want new and departing employees to be added and removed automatically, so that access always matches the corporate directory.

**Acceptance Criteria**:
- A new employee in the directory can sign in within 24 hours.
- A deactivated employee loses access within 1 hour.
- Removed users cannot see past or future carpool groups.

**Priority**: High

### User Story 5
As an IT administrator, I want to assign roles to users, so that only authorized people can see company-wide reports.

**Acceptance Criteria**:
- The system supports at least the roles employee, HR manager, facility manager and sustainability officer.
- Users without a report role cannot open company-wide reports.
- Role changes take effect at the next sign-in.

**Priority**: Medium

### User Story 6
As a carpool participant, I want to message my carpool group, so that we can agree on schedules and changes.

**Acceptance Criteria**:
- Members of a carpool group can send and read messages in the app.
- A message reaches every group member within 5 seconds.
- Only members of the group can read its messages.

**Priority**: High

### User Story 7
As a carpool participant, I want my carpool schedule to sync with my calendar, so that I do not miss a ride.

**Acceptance Criteria**:
- Rides appear in Outlook and Google Calendar.
- A schedule change in the app updates the calendar within 15 minutes.
- Group members receive a notification when a ride is changed.

**Priority**: Medium

### User Story 8
As a sustainability officer, I want to see the CO2 saved by each trip, so that I can measure progress toward our environmental goals.

**Acceptance Criteria**:
- Each completed trip shows the estimated CO2 saved in kilograms.
- The total updates in real time after each trip.
- The calculation uses the same method for every trip and is documented.

**Priority**: High

### User Story 9
As a sustainability officer, I want monthly and annual sustainability reports, so that I can share results with stakeholders.

**Acceptance Criteria**:
- Reports can be exported as PDF and CSV.
- Each report shows total CO2 saved and the number of trips.
- Reports can be filtered by department and by region.

**Priority**: Medium

### User Story 10
As an HR manager, I want to see the cost savings for employees who carpool, so that I can show the value of the wellness program.

**Acceptance Criteria**:
- The system shows the savings per employee and for the whole company.
- The savings compare carpooling with public transit and parking costs.
- The report can be exported for the finance team.

**Priority**: High

### User Story 11
As a facility manager, I want to reserve parking spots for carpoolers, so that I can reduce parking demand.

**Acceptance Criteria**:
- Carpool groups with at least 2 members can reserve a spot.
- Reserved spots are released if no member checks in within 15 minutes of the start.
- The number of reserved spots appears in the parking dashboard.

**Priority**: Medium

### User Story 12
As a facility manager, I want to see real-time parking availability, so that I can plan the use of the lot.

**Acceptance Criteria**:
- Availability is updated at least every 5 minutes.
- The dashboard shows free, reserved and occupied spots.
- The data can be exported to the parking management system.

**Priority**: Low
