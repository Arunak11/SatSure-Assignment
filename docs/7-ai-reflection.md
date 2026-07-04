# AI Reflection

## Purpose of AI Use
AI was used in this assignment to accelerate analysis, structure documentation, and explore test design options. The intent was to use AI for drafting and ideation while keeping engineering judgment central to all decisions.

## AI Tools Used
- GitHub Copilot: primary coding assistant for generating documentation structure, page object patterns, test steps, and automation guidance.
- ChatGPT: used for requirement clarification, brainstorming defect scenarios, and reviewing output consistency against the assignment context.
- VS Code Copilot Chat: used for interactive refinement, phrasing, and formatting the final deliverables.

## Tasks AI Assisted With
- Requirement analysis: AI helped organize the provided requirements into a clear, structured document.
- Test scenario brainstorming: AI assisted in identifying high-risk and high-value test scenarios.
- Test case drafting: AI provided templates and ensured each case mapped back to functional requirements.
- Page Object creation: AI suggested a clean automation layer structure and naming convention for the autocomplete form.
- Playwright scripting: AI helped draft stable selectors and test flow patterns for the UI automation.
- API test generation: AI guided the design of contract validation checks and payload field verification.
- Documentation improvements: AI improved readability, consistency, and professional tone across assignment artifacts.
- Refactoring suggestions: AI suggested clearer wording and helped remove redundant or unsupported content.

## Manual Engineering Decisions
- Confirmed scope and excluded out-of-scope features such as login and admin configuration.
- Prioritized test scenarios based on business risk, user impact, and the assignment objective.
- Reviewed and validated each AI-generated output against the stated requirements.
- Applied manual judgment to remove unsupported or speculative test ideas.
- Decided how to separate UI and API coverage while keeping both within the same framework.

## Why UI and API Cases Are Separated But in the Same Framework
UI and API tests are separated because they validate different layers of the application: the UI verifies user interactions and visual feedback, while API tests verify backend contract behavior and data persistence. They are still part of the same framework because they share common test infrastructure, fixtures, data models, and reporting. This separation improves clarity, maintainability, and debugging while allowing a unified automation strategy across the same application under test.

## Examples of AI Incompleteness or Incorrectness
- Some AI-generated scenarios implied functionality not explicitly defined in the requirements, such as keyboard navigation support.
- Initial AI payload examples omitted strict contract typing requirements for `locale` and `completed`, which were corrected after manual review.
- AI sometimes produced generic wording that needed to be tightened to the exact assignment scope.

## Validation and Correction Process
- Manually reviewed all AI-generated sections against the assignment prompt.
- Cross-checked requirements, scenarios, test cases, and defect reports to ensure consistency.
- Verified that each test artifact was measurable and directly supported by the provided HTML structure and requirements.
- Corrected wording and removed any content that introduced unsupported assumptions.

## How AI Improved the Work
- Productivity: Reduced time spent on repetitive drafting and formatting tasks.
- Development speed: Helped quickly generate initial drafts for documents and test structures.
- Documentation quality: Improved consistency and professional tone across deliverables.
- Code quality: Suggested clearer automation patterns and more maintainable page object structure.
- Learning: Exposed alternative test design techniques and helped validate contract testing approaches.

## Limitations Encountered
- AI cannot infer behavior outside the assignment’s defined requirements.
- Outputs required active review to avoid unsupported assumptions.
- AI suggestions were sometimes too broad for the narrowly scoped practical assignment.
- The tool is a drafting assistant, not a replacement for final engineering decisions.

## Lessons Learned
- Use AI as a drafting and brainstorming partner, not as a source of truth.
- Always validate AI output against explicit requirements.
- Keep AI-generated work transparent and subject to review.
- Preserve manual control over risk prioritization and scope decisions.
- Accept that AI can improve speed, but final quality remains a human responsibility.

## Best Practices for Responsible AI Use in Testing
- Review and validate every AI-generated output before accepting it.
- Keep AI usage transparent in documentation.
- Use AI for ideation, structure, and drafting, not for final assertion without review.
- Avoid claiming AI wrote the final solution; acknowledge it as a support tool.
- Ensure all test artifacts are directly mapped to known requirements and risks.

## API Test Strategy

The assignment did not provide a live backend API endpoint. Therefore, API automation was implemented using mocked HTTP responses to validate request handling, response schema, data types, and business logic. The test suite uses the `responses` library to stub HTTP interactions for fast, hermetic runs suitable for local development and CI. For manual end-to-end verification, the framework also includes a lightweight Flask mock server that mimics the FR-05 contract and listens on `localhost:8000`.

If a real backend becomes available, the framework supports execution against it by configuring the `API_BASE_URL` environment variable; tests will target the provided endpoint for integration validation.

## Key Takeaways
- AI accelerated drafting and helped organize work, but all outputs were manually reviewed and validated.
- UI and API cases were separated to reflect different validation layers, while still sharing a unified test framework.
- Responsible AI use means using it for support, not as the final decision maker.
- Manual review and requirement alignment were essential to deliver high-quality test artifacts.
