# Foundations of Coding Agents with GitHub Copilot

Student Lab Guide

---

# Day 1 - Understanding and Guiding the Agent

## Lab 1: Explore the Codebase

### Objective

Use GitHub Copilot Chat to understand an unfamiliar project.

### Business Scenario

You have joined the Commercial Analytics team.

The team maintains a Sales Analytics application that combines customer and opportunity data to produce business metrics used by Sales leadership.

Your first task is to understand the existing codebase.

### Tasks

1. Open the repository.
2. Explore the files.
3. Use Copilot Chat to answer:

```text
Explain the purpose of this repository.
```

Then ask:

```text
Summarize the architecture of this application.

Include:
- Data sources
- Processing steps
- Business metrics
- Potential risks
```

### Challenge

Ask Copilot:

```text
Create a developer onboarding summary for this project.
```

### Success Criteria

You can explain:

- What the application does
- How data flows through the system
- Where business calculations occur

---

## Lab 2: Review Before Coding

### Objective

Learn the agent planning process.

### Business Scenario

Management is concerned about maintainability.

You have been asked to review the project before making any code changes.

### Tasks

Use Chat or Agent Mode:

```text
Review this repository.

Identify issues related to:

- Error handling
- Logging
- Testing
- Documentation
- Code quality

Create a prioritized remediation plan.

Do not modify files.
```

### Discussion

Review the output and discuss:

1. Which recommendations are highest priority?
2. Which recommendations require human review?
3. Which changes could be delegated to an agent?

### Success Criteria

You have a documented improvement plan.

---

## Lab 3: Context Engineering

### Objective

Experience how context affects Copilot output.

### Exercise A

Prompt:

```text
Improve metrics.py
```

Review the response.

### Exercise B

Prompt:

```text
Using:

@file src/metrics.py
@docs docs/business_requirements.md

Improve metrics.py.

Requirements:

- Apply business rules correctly
- Add type hints
- Remove duplicated logic
- Add documentation

Explain your reasoning.
```

### Discussion

Compare:

- Accuracy
- Relevance
- Quality of recommendations

### Success Criteria

You can explain why context improves results.

---

## Lab 4: Requirements Validation

### Objective

Use Copilot to compare implementation against requirements.

### Business Scenario

Sales leadership believes dashboard calculations may be incorrect.

### Tasks

Reference:

```text
@docs docs/business_requirements.md
```

Prompt:

```text
Review the codebase and identify any violations
of documented business requirements.
```

Follow up with:

```text
Show examples where calculations may not match requirements.
```

### Challenge

Ask:

```text
Generate a defect report suitable for a Jira ticket.
```

### Success Criteria

You identify at least one potential issue.

---

## Lab 5: Define Team Standards

### Objective

Create reusable development standards.

### Business Scenario

Your team wants consistent Copilot output.

### Tasks

Create:

```text
copilot-instructions.md
```

Include:

- Python standards
- Testing requirements
- Documentation standards
- Business rules

### Prompt

```text
Generate a copilot-instructions.md file for a data
engineering and analytics team.
```

### Test

Re-run a previous prompt and compare the output before and after creating instructions.

### Success Criteria

Copilot follows project standards more consistently.

---

## Lab 6: Refactor the ETL Pipeline

### Objective

Use Agent Mode to implement changes safely.

### Business Scenario

The ETL process has become difficult to maintain.

### Tasks

Prompt:

```text
Refactor src/etl.py.

Requirements:

- Add logging
- Add error handling
- Add type hints
- Improve maintainability
- Preserve functionality
```

### Agent Review

Before accepting changes:

- Review every modification
- Reject anything unnecessary
- Ask questions when unsure

### Success Criteria

Refactored ETL code passes verification.

---

## End-of-Day Challenge

Prompt:

```text
Recommend three additional improvements
for this repository and implement them.
```

Prepare to discuss your results with the class.

---

# Day 2 - Agent-Driven Development

## Lab 7: Generate Unit Tests

### Objective

Create automated tests using Copilot.

### Business Scenario

The repository has poor test coverage.

### Tasks

Prompt:

```text
Generate pytest tests for metrics.py.

Cover:

- Revenue calculations
- Win rate
- Empty datasets
- Invalid inputs
```

### Challenge

Ask:

```text
Identify additional edge cases that should be tested.
```

### Success Criteria

Tests execute successfully.

---

## Lab 8: Investigate Failures

### Objective

Use Copilot to debug issues.

### Business Scenario

A recent release introduced defects.

### Tasks

Run the provided failing tests.

Prompt:

```text
Analyze the failing tests.

Determine:

- Root cause
- Impact
- Proposed solution
```

### Follow-Up

Ask:

```text
Implement the fix and explain why it works.
```

### Success Criteria

Tests pass after correction.

---

## Lab 9: Implement a New Feature

### Objective

Drive development from a business request.

### GitHub Issue

```text
Add Revenue by Customer Segment reporting.
```

### Tasks

Prompt:

```text
Implement the feature.

Requirements:

- Create calculations
- Generate tests
- Update documentation
```

### Review

Before accepting:

- Verify requirements
- Review generated code
- Confirm tests

### Success Criteria

Feature is complete and tested.

---

## Lab 10: Commercial Analytics Features

### Objective

Develop useful business insights.

### Choose One

#### Option A

```text
Top Customers Report
```

#### Option B

```text
Revenue by Product
```

#### Option C

```text
Average Deal Size by Segment
```

### Prompt

```text
Design and implement this feature.

Include:
- Calculations
- Tests
- Documentation
```

### Success Criteria

Working implementation with tests.

---

## Lab 11: Working with Context Sources

### Objective

Understand how agents use context.

### Tasks

Experiment with:

```text
@file
@codebase
@docs
```

### Example Prompts

```text
Using @docs, identify business rules
affecting revenue calculations.
```

```text
Using @codebase, explain where customer
segmentation is implemented.
```

```text
Using @file src/metrics.py, explain
how revenue is calculated.
```

### Discussion

How would additional enterprise context improve results?

Examples:

- Internal documentation
- Data dictionaries
- Power BI standards
- Data governance guidelines

---

## Lab 12: Generate Documentation

### Objective

Use Copilot to improve project documentation.

### Tasks

Prompt:

```text
Generate developer documentation for this project.

Include:

- Architecture overview
- ETL workflow
- Metric definitions
- Testing approach
```

### Challenge

Generate:

```text
Executive summary of the solution
for non-technical stakeholders.
```

### Success Criteria

Documentation accurately reflects the application.

---

## Lab 13: Perform a Code Review

### Objective

Use Copilot as a reviewer.

### Tasks

Prompt:

```text
Perform a code review of this repository.

Evaluate:

- Maintainability
- Security
- Performance
- Testing
- Documentation
```

### Follow-Up

Ask:

```text
Rank the findings by business risk.
```

### Success Criteria

Review findings are actionable and justified.

---

# Final Lab: Issue to Pull Request

## Objective

Experience a complete AI-assisted workflow.

### Business Request

Sales leadership wants a dashboard-ready dataset containing:

- Revenue
- Win Rate
- Customer Segment
- Product Rankings

### Tasks

Use Chat, Edits, or Agent Mode to:

1. Analyse requirements
2. Create a plan
3. Implement changes
4. Generate tests
5. Update documentation
6. Prepare a pull request summary

### Final Deliverables

Your repository should contain:

- Updated code
- Passing tests
- Updated documentation
- PR summary

---

# Reflection Questions

1. Which Copilot capability delivered the most value?
2. When was human review most important?
3. How could these techniques apply to your own analytics projects?
4. What context would improve Copilot's effectiveness within your organisation?
5. Which tasks should remain human-led and which could be agent-assisted?

---

# Course Outcomes

By the end of this lab sequence you should be able to:

- Use Copilot Chat effectively
- Work with Agent Mode safely
- Apply context engineering techniques
- Create and use project instructions
- Refactor existing code
- Generate and improve tests
- Debug issues with AI assistance
- Generate useful technical documentation
- Perform AI-assisted code reviews
- Move from a business requirement to a pull request using GitHub Copilot