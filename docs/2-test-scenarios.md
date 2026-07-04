# Test Scenarios

## Top 10 High-Value Test Scenarios

### TS-01: Valid suggestion selection and submission
- Description: Verify the user can select an item from the suggestion list, submit the form, receive a successful response, and see the success message.
- Functional Requirement(s) Covered: FR-01, FR-04, FR-05
- Risk Level: Critical
- Business Justification: Core happy path for the autocomplete form; failure blocks basic form completion and data persistence.
- Test Type: UI / API
- Priority: P1

### TS-02: Valid free-text entry submission
- Description: Verify the user can enter text directly into the input field without selecting a suggestion, submit the form, and receive the appropriate success or validation response.
- Functional Requirement(s) Covered: FR-01, FR-04, FR-05
- Risk Level: High
- Business Justification: Ensures free-text behavior works as expected when users do not use suggestion selection.
- Test Type: UI / API
- Priority: P1

### TS-03: Default prefix filtering updates suggestions correctly
- Description: Verify that typing characters shows only suggestions that begin with the entered prefix and hides non-matching suggestions.
- Functional Requirement(s) Covered: FR-02
- Risk Level: High
- Business Justification: Key filtering behavior that directly affects user experience and usability of autocomplete.
- Test Type: UI
- Priority: P1

### TS-04: Configurable match-anywhere filtering behavior
- Description: Verify that when backend configuration enables match-anywhere mode, suggestions containing the entered substring remain visible.
- Functional Requirement(s) Covered: FR-03
- Risk Level: High
- Business Justification: Validates configurable search behavior and prevents regression in alternate matching mode.
- Test Type: UI / Integration
- Priority: P1

### TS-05: Invalid input displays error message
- Description: Verify that submitting invalid input shows the error message instead of the success message and that invalid data is not persisted.
- Functional Requirement(s) Covered: FR-04
- Risk Level: Critical
- Business Justification: Protects data integrity and ensures users receive correct feedback for invalid submissions.
- Test Type: UI / API
- Priority: P1

### TS-06: Request payload includes required backend contract fields
- Description: Verify the persisted API request contains `account_id`, `account_email`, `start_date`, `end_date`, `locale`, `text`, `suggestion_list`, and `completed`.
- Functional Requirement(s) Covered: FR-05
- Risk Level: High
- Business Justification: Ensures backend receives the expected contract and avoids data mismatch or processing failures.
- Test Type: API
- Priority: P1

### TS-07: Suggestion list handles no matching prefix results
- Description: Verify that when typed characters do not match any suggestion prefix, the suggestion list hides all non-matching options.
- Functional Requirement(s) Covered: FR-02
- Risk Level: Medium
- Business Justification: Confirms correct negative filtering behavior and prevents stale or misleading suggestions.
- Test Type: UI
- Priority: P2

### TS-08: Suggestion list handles no matching substring results in match-anywhere mode
- Description: Verify that when match-anywhere mode is enabled and the typed text does not appear in any suggestion, no suggestions remain visible.
- Functional Requirement(s) Covered: FR-03
- Risk Level: Medium
- Business Justification: Validates the fallback behavior for configurable matching and guards against unexpected suggestion visibility.
- Test Type: UI / Integration
- Priority: P2

### TS-09: Success message displays only on HTTP 200 response
- Description: Verify that the success message appears only when the backend returns HTTP status code 200 and not for error responses.
- Functional Requirement(s) Covered: FR-04
- Risk Level: High
- Business Justification: Prevents false success feedback and ensures correct user communication after submission.
- Test Type: UI / API
- Priority: P2

### TS-10: Locale and timestamps are populated in submission payload
- Description: Verify that `locale` is formatted as IETF BCP 47 and `start_date`/`end_date` are recorded in the user’s local time.
- Functional Requirement(s) Covered: FR-05
- Risk Level: Medium
- Business Justification: Ensures local-context metadata is present for auditability, analytics, and downstream processing.
- Test Type: API
- Priority: P2

## Coverage Summary

- Functional Requirements Covered:
  - FR-01: Text entry and suggestion selection behavior
  - FR-02: Prefix-based suggestion filtering
  - FR-03: Configurable match-anywhere suggestion filtering
  - FR-04: Form submission, success and error handling
  - FR-05: Backend data contract validation

- High-Risk Areas:
  - Form submission path and API contract alignment
  - Invalid input validation and error message handling
  - Configurable suggestion filtering mode
  - Core happy-path suggestion selection and free-text entry

- Assumptions:
  - Login and admin configuration are out of scope.
  - Suggestion list filtering behavior is observable in the UI.
  - The backend configuration can be toggled for match-anywhere mode.
  - Success is defined by HTTP 200 and error by invalid submission only.

- Recommended Automation Candidates:
  - TS-01: suggestion selection and successful submission
  - TS-03: default prefix filtering behavior
  - TS-04: configurable match-anywhere filtering
  - TS-05: invalid submission and error message handling
  - TS-06 / TS-10: API payload contract and metadata verification

## Review Notes

1. Are any important scenarios missing?
   - The list covers the main positive, negative, and configurable behaviors for the form. A scenario for keyboard accessibility would be valuable if the application is required to support keyboard interaction, but it is not currently specified.

2. Which scenarios should be automated first?
   - TS-01, TS-03, TS-04, TS-05, and TS-06 should be automated first because they cover the highest business risk and core functional flow.

3. Which scenarios would you keep manual and why?
   - TS-07 and TS-08 can remain manual initially if automation time is limited, since they are lower-risk negative filtering checks. They are still important for exploratory validation but do not block core functionality.

