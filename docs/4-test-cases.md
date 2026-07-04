# Test Cases

## Test Cases

### TC-01: Suggestion selection and successful submission
| Field | Details |
|---|---|
| Test Case ID | TC-01 |
| Title | Select suggestion from the autocomplete list and submit successfully |
| Objective | Confirm that selecting a suggestion populates the input, submits the form, and displays success for a valid response. |
| Requirement Reference | FR-01, FR-04, FR-05 |
| Priority | P1 |
| Preconditions | User is logged in and on `https://test.com/autocomplete-form`; suggestion list is visible. |
| Test Data | Input text: `agile`; selected suggestion: `agile methodology` |
| Steps | 1. Enter `agile` in the input field.
2. Select `agile methodology` from the suggestion list.
3. Click `Next`.
4. Observe the API request and response. |
| Expected Result | The selected suggestion appears in the input field, the request is sent, the backend returns HTTP 200, and the success message is displayed. |
| Post Conditions | Form submission is completed; success state is displayed. |
| Automation Candidate | Yes |
| Automation Reason | High-value happy path suitable for UI/API automation and regression verification. |
| Primary Technique | Positive Testing |

### TC-02: Free-text submission with valid response
| Field | Details |
|---|---|
| Test Case ID | TC-02 |
| Title | Submit valid free-text input without selecting a suggestion |
| Objective | Verify that direct text entry can be submitted and accepted when it satisfies validation. |
| Requirement Reference | FR-01, FR-04, FR-05 |
| Priority | P1 |
| Preconditions | User is on the autocomplete form; no suggestion is pre-selected. |
| Test Data | Input text: `agile methodology process testing` |
| Steps | 1. Enter the full free text into the input field.
2. Do not select a suggestion item.
3. Click `Next`.
4. Observe submission and feedback. |
| Expected Result | The text is submitted, backend returns HTTP 200, and the success message is displayed. |
| Post Conditions | Form submission is completed with success feedback. |
| Automation Candidate | Yes |
| Automation Reason | Validates free-text flow and API response handling in core functional path. |
| Primary Technique | Equivalence Partitioning |

### TC-03: Default prefix filtering behavior
| Field | Details |
|---|---|
| Test Case ID | TC-03 |
| Title | Verify default prefix-based suggestion filtering |
| Objective | Ensure suggestions are filtered by prefix when the user types text. |
| Requirement Reference | FR-02 |
| Priority | P1 |
| Preconditions | Autocomplete form is loaded with suggestion list displayed. |
| Test Data | Input text: `agile meth` |
| Steps | 1. Type `agile meth` into the input field.
2. Observe which suggestions remain visible. |
| Expected Result | Only suggestions beginning with `agile meth` remain visible; non-prefix suggestions are hidden. |
| Post Conditions | Suggestion list state is updated based on prefix matching. |
| Automation Candidate | Yes |
| Automation Reason | Critical UI filtering behavior that is stable and repeatable. |
| Primary Technique | Boundary Value Analysis |

### TC-04: Configurable match-anywhere filtering behavior
| Field | Details |
|---|---|
| Test Case ID | TC-04 |
| Title | Verify match-anywhere suggestion filtering when enabled |
| Objective | Confirm suggestions remain visible when typed text appears anywhere in the suggestion item under configurable mode. |
| Requirement Reference | FR-03 |
| Priority | P1 |
| Preconditions | Backend configuration is set to match-anywhere mode and autocomplete form is loaded. |
| Test Data | Input text: `agile method` |
| Steps | 1. Enter `agile method` in the input field.
2. Observe suggestions visible in the list. |
| Expected Result | All suggestions that contain `agile method` anywhere in the text remain visible. |
| Post Conditions | Suggestion filtering is validated in configured mode. |
| Automation Candidate | Yes |
| Automation Reason | Important configurable behavior that should be covered automatically when environment allows mode toggling. |
| Primary Technique | Positive Testing |

### TC-05: Invalid input submission displays error message
| Field | Details |
|---|---|
| Test Case ID | TC-05 |
| Title | Submit invalid input and verify error feedback |
| Objective | Verify the form rejects invalid input and displays the correct error message. |
| Requirement Reference | FR-04 |
| Priority | P1 |
| Preconditions | User is on the autocomplete form; no valid suggestion selected. |
| Test Data | Input text: `invalid option` |
| Steps | 1. Enter `invalid option` in the input field.
2. Click `Next`.
3. Observe response and displayed message. |
| Expected Result | The form submission fails, the error message is displayed, and success message is not shown. |
| Post Conditions | Error state is shown and submission is not accepted. |
| Automation Candidate | Yes |
| Automation Reason | High-risk negative scenario that verifies validation and feedback behavior. |
| Primary Technique | Error Guessing |

### TC-06: No matching suggestions for default prefix filter
| Field | Details |
|---|---|
| Test Case ID | TC-06 |
| Title | Confirm suggestion list hides all options when prefix does not match |
| Objective | Validate the empty-result behavior when typed text matches no suggestion prefixes. |
| Requirement Reference | FR-02 |
| Priority | P2 |
| Preconditions | Autocomplete form is loaded with default suggestion mode. |
| Test Data | Input text: `xyz` |
| Steps | 1. Type `xyz` in the input field.
2. Observe the suggestion list. |
| Expected Result | No suggestions remain visible after typing a non-matching prefix. |
| Post Conditions | Suggestion list correctly reflects no matches. |
| Automation Candidate | Yes |
| Automation Reason | Low-complexity negative filtering check suitable for automation. |
| Primary Technique | Negative Testing |

### TC-07: Backend payload contract validation for successful submit
| Field | Details |
|---|---|
| Test Case ID | TC-07 |
| Title | Validate submission payload contains all FR-05 contract fields with correct types |
| Objective | Ensure the API request payload includes required fields and respects contract data types. |
| Requirement Reference | FR-05 |
| Priority | P1 |
| Preconditions | Form is submitted successfully from the UI or API test harness. |
| Test Data | Input text: `agile methodology` |
| Steps | 1. Enter `agile methodology` and submit the form.
2. Capture the outgoing request payload.
3. Verify all required fields and types. |
| Expected Result | Payload contains `account_id`, `account_email`, `start_date`, `end_date`, `locale`, `text`, `suggestion_list`, and `completed`; types are correct per FR-05. |
| Post Conditions | Backend contract validation is complete for the request. |
| Automation Candidate | Yes |
| Automation Reason | Contract validation is highly automatable and essential for backend reliability. |
| Primary Technique | Contract Testing |

### TC-08: Success message only on HTTP 200 response and error on failure
| Field | Details |
|---|---|
| Test Case ID | TC-08 |
| Title | Verify success is shown only for HTTP 200 and error is shown for non-200 responses |
| Objective | Confirm the UI uses exact backend response status to determine success or error messaging. |
| Requirement Reference | FR-04 |
| Priority | P2 |
| Preconditions | Form submission is configured to return both success and failure responses in test environment. |
| Test Data | Valid input: `agile methodology`; invalid server response scenario: HTTP 400 or 500 |
| Steps | 1. Submit valid input and observe UI on HTTP 200.
2. Simulate a non-200 backend response and submit again.
3. Observe displayed messages. |
| Expected Result | Success message appears only when HTTP 200 is returned; error message appears for non-200 responses. |
| Post Conditions | Response-code-driven messaging behavior is validated. |
| Automation Candidate | Yes |
| Automation Reason | Verifies critical error-handling and user feedback logic reliably with automation. |
| Primary Technique | Boundary Value Analysis |

## Coverage Matrix

| Test Case | Requirement(s) Covered |
|---|---|
| TC-01 | FR-01, FR-04, FR-05 |
| TC-02 | FR-01, FR-04, FR-05 |
| TC-03 | FR-02 |
| TC-04 | FR-03 |
| TC-05 | FR-04 |
| TC-06 | FR-02 |
| TC-07 | FR-05 |
| TC-08 | FR-04 |

## Automation Recommendation
- Automate first: TC-01, TC-02, TC-03, TC-04, TC-05, TC-07.
  - These cases cover the highest business risk, core workflows, suggestion filtering, validation behavior, and backend contract compliance.
- TC-06 and TC-08 are also strong automation candidates, but can follow once the core happy-path and contract tests are stable.
- All eight cases are suitable for automation because they are measurable, repeatable, and directly tied to functional requirements.

## Review Verification
- Exactly 8 test cases are provided.
- Critical functionality is covered across positive workflows, invalid input, suggestion filtering, selection, submission, error handling, and backend contract validation.
- No duplicate scenarios are included.
- Each expected result is measurable and testable.
- The document is written in professional QA style appropriate for submission.
