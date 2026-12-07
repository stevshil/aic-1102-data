# Instructor Demo Runbook

## Purpose and throughline

Use the existing Sales Analytics project to demonstrate GitHub Copilot as a
coding agent across both days of AIC-1102. The continuing business request is:

> Sales leadership needs a dashboard-ready view of won revenue, win rate,
> average won deal size, customer-segment performance, and product rankings.

The demo stays focused on Copilot rather than teaching AWS, Power BI, or a new
data platform. It uses the project files, CSV fixtures, Python, SQLite, and an
optional local MCP server. The demos complement the
[Student Lab Guide](../Lab/StudentLabGuide.md); they are not replacements for
the student exercises.

## Instructor setup

1. Open the [InstructorDemo folder](.) as the VS Code workspace. It contains a
   working copy of the Sales Analytics project and the local MCP server; keep
   the original student files in `../Lab/` unchanged.
2. Confirm VS Code, GitHub Copilot Chat, Agent Mode, a Python 3.12 interpreter,
   and Git are ready. The outer instructor workspace is on branch
   `instructor-starter`; students should work in their own copies of LabFiles.
3. Ensure `python` in the MCP server launch environment resolves to the
   interpreter selected in VS Code, then install the local MCP dependency:

   ```bash
   python -m pip install -r requirements-mcp.txt
   ```

4. Run the focused MCP data checks:

   ```bash
   python -m unittest discover -s tests -p 'test_sales_data.py'
   ```

5. In VS Code, review `.mcp.json`, open the MCP Servers view, start
   `sales-analytics-local`, and verify the server is available before class.
   The local server's tool surface is limited to fixed, read-only analytics
   queries over the supplied CSV files loaded into an in-memory SQLite
   database. It cannot run arbitrary SQL, write files, or reach remote services.
6. Existing ETL labs use pandas and pytest. If you plan to run those labs live,
   make sure those project dependencies are installed as well; the local MCP
   server and its focused tests do not require them.

If MCP setup is unavailable, use Module 4's fallback discussion and continue
with the same data and requirements in Copilot Chat. Do not silently present
the MCP server as connected unless a tool call is visible and returns results.

## Expected data answer card

Use these values to check Copilot's interpretation against the provided files:

| Result | Expected value |
| --- | ---: |
| Won revenue | $64,000 |
| Win rate | 4 of 5 opportunities (80%) |
| Average won deal size | $16,000 |
| Won revenue — Enterprise | $37,000 |
| Won revenue — MidMarket | $18,000 |
| Won revenue — SMB | $9,000 |
| Won revenue — Analytics | $25,000 |
| Won revenue — Reporting | $21,000 |
| Won revenue — DataPlatform | $18,000 |

The business requirements state that only Won opportunities contribute to
revenue, but do not define the win-rate denominator. For this demonstration,
make the assumption explicit: Won opportunities divided by all opportunities.
Ask learners to flag that assumption for business confirmation rather than
treating an undocumented definition as fact.

## Day 1 — Understand and guide the agent

### Module 1 — AI Coding Agent Foundations

**Connects to:** Labs 1–2, codebase exploration and review-before-coding.

**Demonstration**

1. Open the project in Copilot Chat and ask:

   ```text
   Summarize this repository for a developer joining the Sales Analytics team.
   Describe the data flow, the metric code, the current tests, and two risks.
   Cite the files you used. Do not change files.
   ```

2. Switch to Agent Mode and ask for a plan only:

   ```text
   Review src/etl.py and the current project tests. Propose a small,
   behavior-preserving refactor to make this ETL easier to support. Identify
   the files you would change, risks, and how you would verify the change.
   Do not edit files, run commands, or create a commit yet.
   ```

3. Review the proposed plan with the class. Discuss the context window, which
   files the agent inspected, and whether the proposed tool actions are
   necessary. If demonstrating execution, authorize one narrow change, review
   the diff, run its verification, and leave the commit step unapproved.

**Instructor emphasis:** the agent is a tool-using system, not just
autocomplete. Plan → execute → inspect → iterate; permissions and human review
are part of the workflow. Do not approve broad terminal, file, or Git actions
without understanding their effects.

**Transition:** Keep the generated architecture notes and remediation plan as
the context for the next module.

### Module 2 — Context Engineering

**Connects to:** Labs 3–4, prompt comparison and requirements validation.

**Demonstration**

1. Show the zero-shot prompt `Improve metrics.py`. Ask Chat for a proposal
   without editing, then point out missing business definitions and acceptance
   criteria.
2. Repeat with explicit project context:

   ```text
   @file src/metrics.py
   @file docs/business_requirements.md
   @codebase

   Review the metrics implementation against the documented business rules.
   Report each finding with the file and calculation affected. Separate facts
   in the code from assumptions that need business confirmation. Do not edit.
   ```

3. Demonstrate few-shot prompting by giving Copilot one small example finding
   in the desired format, then ask it to report the remaining findings in the
   same format. For a structured reasoning request, ask for a concise,
   verifiable checklist of steps and evidence rather than private reasoning.
   If `@web` is enabled, optionally ask it to verify one current Copilot/MCP
   setup detail against official documentation and cite the source.
4. Refine the request into a change with a bounded outcome:

   ```text
   Using src/metrics.py and docs/business_requirements.md, propose a
   revenue-by-customer-segment calculation. Revenue must include Won
   opportunities only. State the expected output for the supplied CSVs, list
   edge cases, and ask me about any ambiguous business definition before
   implementing. Do not reveal private reasoning; give a concise rationale
   and verifiable steps instead.
   ```

5. Compare the answers. Have learners identify what each reference added,
   which files should not be included, and when a longer reasoning budget is
   worth the extra latency. Show any available memory or context-persistence
   controls as product features, and distinguish persistent project instructions
   from temporary chat context.

**Instructor emphasis:** good context is relevant and bounded. Ask for
assumptions, evidence, and a concise explanation rather than accepting an
unsupported answer.

**Transition:** Convert the standards discovered here into reusable project
instructions in Module 3.

### Module 3 — Configuration Standards

**Connects to:** Lab 5, team standards and repeated-prompt comparison.

**Demonstration**

1. Start from the standards already described in
   [copilot-instructions.md](copilot-instructions.md).
   Create a VS Code project instruction file at
   `.github/copilot-instructions.md` and review what should be universal versus
   project-specific. Contrast Copilot-specific instructions with a shared
   `AGENTS.md` convention for teams using more than one agent.
2. Use Chat to draft; then edit the file to keep it short and actionable. Ask
   for instructions covering:
   - Python style, type hints, docstrings, and focused tests.
   - Won-only revenue and the explicitly stated win-rate assumption.
   - Small diffs, preserving existing behavior, and running tests after edits.
   - No secrets, arbitrary destructive commands, or unreviewed Git commits.
3. Repeat the Module 2 metrics prompt and compare the response before and after
   the instructions are active. Ask Copilot which instructions it followed.
4. Discuss instruction precedence and exclusions. Identify local credentials,
   virtual environments, caches, and generated data as items that should not be
   indexed or sent as prompt context.

**Instructor emphasis:** instructions are versioned defaults, not a substitute
for an explicit task or human review. Exclusions reduce exposure but do not
replace safe repository hygiene.

**Day 1 handoff:** Save the accepted business rules, the project instructions,
and the reviewed implementation plan. On Day 2, the same request gains an
additional context source: a local MCP server.

## Day 2 — Extend and deliver the workflow

### Module 4 — Model Context Protocol (MCP)

**Connects to:** Lab 11, context sources. This live local example supplements
the original discussion-only MCP activity.

**Demonstration**

1. Explain the roles: VS Code/Copilot is the host, the MCP client manages the
   protocol connection, and `mcp_server.py` is a local stdio server. Point to
   `.mcp.json` and the Python SDK dependency; explain that the server starts as
   a local process when VS Code requests it.
2. In the MCP Servers view, inspect the server identity and available tools
   before starting it. Start `sales-analytics-local`; verify startup and
   inspect the exposed capabilities:
   - Tools: `sales_metrics`, `revenue_by_segment`, `revenue_by_product`.
   - Resources: `sales://business-requirements`,
     `sales://data-dictionary`.
   - Prompt: `review_sales_performance`.
3. Ask Copilot to use the local server explicitly:

   ```text
   Use sales-analytics-local to read the business requirements and data
   dictionary, then call the sales metrics, segment, and product tools.
   Summarize the results and distinguish Won-only revenue from win rate.
   Do not modify project files.
   ```

4. Expand the tool calls and compare the results with the answer card. Ask
   learners what access the process has, what each tool can do, and how they
   would reduce that access further in a production MCP deployment.
5. If time permits, invoke the `review_sales_performance` prompt and explain
   how a reusable prompt differs from a tool and a resource.

**Safety checkpoint:** the server reads only the supplied CSVs and business
requirements, loads rows into in-memory SQLite, and offers fixed queries. It
has no write tools, arbitrary SQL input, credentials, or remote connection.
Still inspect the server code and approve local server startup deliberately.

**Fallback:** if the server does not appear or cannot start, verify the selected
Python interpreter has the `mcp` package, review server output, and use the
same resource/tool examples as a whiteboard walkthrough. Do not claim a live
MCP call succeeded without visible tool output.

### Module 5 — Practical Workflows

**Connects to:** Labs 6–10 and 12–13: refactor, test, debug, feature delivery,
documentation, and code review.

**Ticket carried forward:** “Add revenue by customer segment to the
dashboard-ready sales summary.”

**Demonstration**

1. Ask Agent Mode to break the ticket into implementation steps and acceptance
   tests, referencing the business requirements and the MCP answer card. Require
   it to identify that the supplied requirements do not define the win-rate
   denominator.
2. Review and approve a plan that limits changes to the relevant metric/report
   code, focused tests, and directly related documentation. Ask the agent to
   implement the smallest complete change.
3. Generate or refine tests before accepting the implementation. Include:
   - Won and Lost opportunities for the same and different segments.
   - Empty input and a segment with no won revenue.
   - A check that Lost revenue never increases a revenue metric.
4. Run the tests and compare the result against the local MCP answer card.
   Review any mismatch instead of changing expected values to make a test pass.
5. Ask Copilot to document the new calculation and its business assumption.
   Then request a review focused on correctness, security, maintainability,
   tests, and unintended scope. Resolve findings individually and rerun tests.
6. To demonstrate debugging, use a provided failing test in a disposable copy.
   Ask Copilot to reproduce and explain the root cause before requesting the
   smallest fix. After verification, ask it to draft (but do not apply) a
   commit message for the reviewed changes.

**Instructor prompts**

```text
Implement the revenue-by-customer-segment ticket from the approved plan.
Use only the existing project architecture. Revenue must include Won
opportunities only. Add focused tests and update directly related docs.
Keep the change small, do not add cloud services, and do not commit.
```

```text
Review the diff against the business requirements and tests. Report only
actionable findings with file, impact, and evidence. Do not edit files.
```

**Instructor emphasis:** generated tests are hypotheses until run; a passing
test suite is not proof of correct business logic if the assertions encode the
wrong rule. Keep code review, debugging, and documentation connected to the
same ticket.

### Module 6 — GitHub Copilot Features

**Connects to:** final Issue-to-PR lab and the course's Chat, Edits, Agent Mode,
Coding Agent, Spaces, Extensions, and GitHub integration topics.

**Demonstration**

1. Run a small explanation in inline chat, then compare the same question in
   Chat and Edits. Use a simple request such as “Explain the win-rate formula
   in `src/report.py`; do not change it.”
2. Use the same feature request to compare task fit:
   - **Chat:** explain the code or discuss an ambiguous business definition.
   - **Edits:** make a bounded change to one or two selected files.
   - **Agent Mode:** coordinate the multi-file feature, tests, and docs.
   - **Coding Agent:** assign an issue and review the resulting PR, if an
     approved GitHub repository and permissions are available.
3. Compare available model choices on the same small task. Ask learners to
   evaluate quality, latency, and fit rather than treating one model as best for
   every task; the available models depend on the Copilot plan and policy.
4. Contrast a direct file reference with a codebase question to discuss local,
   remote, and basic workspace indexing. Show Spaces or Extensions only if
   enabled for the instructor's account. Use the business requirements and
   data dictionary as curated context; do not install an extension or connect a
   service just to complete the demo.
5. If a connected repository is available, create an issue using the ticket
   above, assign it to the Coding Agent, and review the PR, test evidence, and
   generated summary. Do not merge automatically.
6. If there is no authorized GitHub repository, paste the issue text into
   Agent Mode locally, inspect the Git diff, run tests, and ask Copilot to
   draft a PR summary. Explain which steps would move to GitHub in the
   connected workflow.

**Closing prompt**

```text
Prepare a pull request summary for the reviewed revenue-by-segment change.
Include the business request, implementation, tests run and results, known
assumptions, and any remaining risks. Do not claim a test or review occurred
unless the evidence is visible in this session.
```

**Final instructor wrap-up:** trace the request from issue to plan, context,
configuration, MCP-assisted fact checking, implementation, tests, review, and
PR summary. Ask learners where they kept human approval in the loop and which
parts they would not delegate without stronger controls.

## Module-to-lab crosswalk

| Course module | Existing lab material |
| --- | --- |
| 1. AI Coding Agent Foundations | Labs 1–2 |
| 2. Context Engineering | Labs 3–4 |
| 3. Configuration Standards | Lab 5 |
| 4. Model Context Protocol | Lab 11, enhanced with this local server |
| 5. Practical Workflows | Labs 6–10 and 12–13 |
| 6. GitHub Copilot Features | Final Issue-to-PR lab |

## References

- [Published AIC-1102 course outline](https://www.ascendientlearning.com/it-training/generative-ai/found-code-assistant-github-72014-detail.html)
- [Instructor demo setup](README.md)
- [Lab overview](../Lab/README.md)
- [Student Lab Guide](../Lab/StudentLabGuide.md)
- [Original LabFiles](../Lab/LabFiles/README.md)
