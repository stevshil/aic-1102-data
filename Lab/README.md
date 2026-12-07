# Copilot AIC-1102 for Data

This lab follows a sequence that every lab directly supports the published course objectives, while the story remains recognisably close to a sales analytics team using Python ETL, SQL, Power BI, Athena, or Glue. You don't need any of those platforms installed because the skills being taught are Copilot skills, not platform skills.

All the files you need are in LabFiles-v1 folder. Copy this folder to your system and open it in VS Code.

If you want the intentionally failing tests then use LabFiles-v2, as well as solutions and templates.

# Day 1

## Theme: Understanding and Guiding the Agent

### Lab 1: Meet the Codebase

**Related Module:** AI Coding Agent Foundations

**Scenario**

Sales Analytics application has been inherited from another team.

Explore:
- sales-analytics-demo/

**Tasks**

Use Chat to answer:
```
Summarize this project.

Identify:
- Purpose
- Data flow
- Major modules
- Potential risks
```

Then:
```
Create an architecture overview.
```

**Learning Goals:**
- Workspace indexing
- Codebase understanding
- Context awareness
- Chat interactions

**Deliverable:**
- Markdown architecture summary.

### Lab 2: Agent Planning and Review

**Related Module:** Agent Foundations

**Scenario**

Management reports frequent ETL failures.

**Tasks**

Prompt:
```
Review this repository.

Produce a remediation plan for:

- Error handling
- Logging
- Testing
- Documentation

Do not make changes yet.
```

Review the plan.

Then:
```
Implement phase 1 only.
```

**Learning Goals:**
- Plan → Execute → Iterate
- Human approval workflow
- Agent review process

**Deliverable:**

- Improvement plan.

### Lab 3: Context Engineering

**Related Module:** Context Engineering

**Exercise A**

Poor prompt:
```
Improve metrics.py
```

**Exercise B**

Rich prompt:
```
Using:

@file metrics.py
@docs business_requirements.md

Improve metrics.py.

Requirements:

- Revenue must only include Won deals
- Remove duplicated logic
- Add docstrings
- Add type hints

Explain every recommendation.
```

**Learning Goals:**
- Context quality
- Prompt quality
- Reference systems

**Deliverable:**
- Side-by-side comparison.

### Lab 4: Business Rule Validation

**Related Module:** Context Engineering

**Scenario**

The business team suspects reports are wrong.

Ask:
```
Compare implementation against:

@docs business_requirements.md
```

Questions:
```
Identify violations.
Show impacted calculations.
Recommend fixes.
```

**Learning Goals:**
- Using documentation as context
- Requirements checking
- Agent reasoning

**Deliverable:**
- Defect report.

### Lab 5: Create Team Standards

**Related Module:** Configuration Standards

**Tasks**

Create:
```
copilot-instructions.md
```

Requirements:
```
Python 3.12
Type hints required
Pytest required
Structured logging
PEP8
Docstrings
```

Then re-run earlier prompts.

**Learning Goals:**
- Project instructions
- Consistent outputs
- Team governance

**Deliverable:**
- Team Copilot configuration.

### Lab 6: Refactor the ETL

**Related Module:** Practical Workflows

**Scenario**

ETL is difficult to support.

Prompt:
```
Refactor etl.py.

Requirements:

- Error handling
- Logging
- Separation of concerns
- Type hints
- Documentation
```

**Learning Goals:**
* Agent implementation
- Controlled refactoring
- Review workflow

**Deliverable:**
- Refactored ETL.

### End of Day Challenge

Task:
```
Improve repository quality by at least three meaningful enhancements.
```

Teams compare results.

# Day 2

## Theme: Agent-Driven Development

### Lab 7: Generate Automated Tests

**Related Module:** Practical Workflows

**Tasks**

Prompt:
```
Generate pytest tests for metrics.py.

Cover:

- Revenue calculation
- Win rate
- Edge cases
- Empty datasets
```

**Learning Goals:**
- Test generation
- Test coverage
- Validation by AI

**Deliverable:**
- Working test suite.

### Lab 8: Debugging Session

**Related Module:** Practical Workflows

Introduce defects:

1. Defect 1
   - Wrong win-rate formula.
2. Defect 2
   - Incorrect revenue calculation.
3. Defect 3
   - Missing columns handling.

Prompt:
```
Investigate the failing tests.

Determine:

- Root cause
- Recommended correction
- Risk of changes
```

**Learning Goals:**
- AI-assisted debugging
- Code reasoning
- Root cause analysis

**Deliverable:**
- Bug fixes.

### Lab 9: New Feature Development

**Related Module:** Practical Workflows

Create GitHub Issue:
```
Feature:
Revenue by Customer Segment
```

Ask Copilot:
```
Implement the feature.
Generate tests.
Update documentation.
```

**Learning Goals:**
- Feature implementation
- Multi-file changes
- Test generation

**Deliverable:**
- Completed feature.

## Lab 10: Data Analytics Use Cases

Now make it feel like their actual job.

1. Issue 1
- Add top customers report.
2. Issue 2
- Calculate average deal size by segment.
3. Issue 3
- Create product revenue rankings.

Choose at least one.

**Learning Goals:**
- Analytics-focused development
- Requirements translation

### Lab 11: MCP Concepts Without MCP Infrastructure

We don't have the servers available in his course, but we can do the following:

Demonstration

Use:
```
@file
@docs
@codebase
```

Discuss:
```
What would happen if a Power BI MCP server or Athena MCP server existed?
```

You will see how additional context sources would work.

**Learning Goals:**
- MCP concepts
- Tool extensions
- Future enterprise usage

### Lab 12: Documentation Generation

**Tasks**

Prompt:
```
Generate:

- Architecture overview
- ETL flow documentation
- Module descriptions
- Developer onboarding guide
```

**Learning Goals:**
- Documentation workflows
- Knowledge transfer

**Deliverable:**
- Repository documentation.

### Lab 13: Code Review

**Related Module:** Copilot Features

Prompt:
```
Perform a code review.

Focus on:

- Security
- Maintainability
- Testing
- Performance
```

**Learning Goals:**
- AI-assisted reviews
- Pull-request workflows

**Deliverable:**
- Review report.

### Final Lab: Issue to Pull Request

This aligns directly with the course objective.

GitHub Issue:
```
Sales leadership wants a dashboard-ready dataset that includes:

- Customer segment
- Revenue
- Win rate
- Product rankings
```

Use:
- Chat
- Agent Mode
- Edits
- Code review

Workflow:
```
Issue
  ↓
Plan
  ↓
Implement
  ↓
Test
  ↓
Document
  ↓
Review
  ↓
PR Summary
```

**Final Deliverables:**
- Working code
- Tests
- Documentation
- PR description