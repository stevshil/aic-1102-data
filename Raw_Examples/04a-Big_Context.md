# Example project context

This README focuses on creating the relevant context files for a project that;
- an organisation deliverying analytical solutions with insight for sales
- Working with Python and various data products, such as Power BI, Terradata, SageMaker
- Creating ETL pipelines
- GitHub & Copilot for coding/troubleshooting/dev workflows.

## Creating the project wide instructions

The best approach is to create a **GitHub Copilot custom instructions file** (`.github/copilot-instructions.md`) that provides Copilot with an understanding of your team's business context, technology stack, development standards and expectations.

This gives Copilot a consistent understanding of your environment whenever you're developing ETLs, troubleshooting Python, working with AWS or developing Power BI solutions.

Copilot context template (*.github/copilot-instructions.md*);

---

### Commercial Data & Analytics – Copilot Context

**Purpose**

We are a Data & Analytics team within the Commercial organisation. Our primary responsibility is to deliver analytical solutions, data products and actionable insights that support decision-making across our Sales and Product teams.

Our work focuses on transforming business data into reliable, accessible and meaningful information that helps the organisation understand performance, identify opportunities, improve products and make informed commercial decisions.

**Business Context**

Our solutions support a range of commercial activities, including:

- Sales performance analysis and reporting.
- Product performance and customer insights.
- Data integration, transformation and enrichment.
- Automated reporting and analytical pipelines.
- Business intelligence and self-service analytics.
- Data-driven decision support.

**Technology Environment**

Our current technology landscape consists of:

| Technology     | Purpose                                                   |
| -------------- | --------------------------------------------------------- |
| Python         | ETL development, automation and data processing           |
| Windows        | Local development workstations and execution environments |
| Teradata       | Enterprise data warehouse and SQL-based data processing   |
| Power BI       | Reporting, dashboards and business intelligence           |
| AWS Glue       | Cloud-based ETL and data integration                      |
| AWS Athena     | Serverless SQL querying                                   |
| Apache Iceberg | Open table format for analytical data lakes               |
| AWS SageMaker  | Machine learning and advanced analytics                   |
| GitHub         | Source control and collaborative development              |
| VS Code        | Primary development environment                           |
| GitHub Copilot | AI-assisted coding and development                        |

**Modernisation Strategy**

We are progressively modernising legacy analytical solutions and ETL processes by migrating towards AWS-based data architectures.

Our strategic direction is to:

- Reduce reliance on legacy, workstation-based ETL processes.
- Develop scalable, reusable and maintainable data pipelines.
- Adopt cloud-native services, primarily AWS Glue and Athena.
- Use Apache Iceberg for reliable analytical data storage and management.
- Enable more advanced analytics and machine learning through SageMaker.
- Improve automation, deployment, monitoring and operational reliability.
- Maintain and enhance existing Teradata and Power BI solutions where appropriate.

**Development Approach**

We primarily use GitHub Copilot within VS Code to assist with:

- Python ETL development and refactoring.
- SQL development and query optimisation.
- Troubleshooting and debugging.
- AWS Glue development.
- Data transformation and validation.
- Documentation and code reviews.
- Test development and automation.
- Exploring Power BI development using Copilot and MCP (Model Context Protocol).

**Expectations When Assisting With Development**

When generating code, providing recommendations or troubleshooting, follow these principles:

1. Prioritise clean, readable, maintainable and reusable code.
2. Follow Python best practices, including appropriate error handling, logging and documentation.
3. Consider performance and scalability when processing large datasets.
4. Avoid unnecessary dependencies and prefer established libraries.
5. Use parameterisation and externalised configuration rather than hardcoded values.
6. Consider data quality, validation, null handling and duplicate records in ETL processes.
7. Make ETL pipelines repeatable, reliable and safe to rerun.
8. Consider incremental processing and efficient data loading where appropriate.
9. Provide clear explanations of complex code and architectural decisions.
10. Consider both our existing Windows/Teradata environment and our evolving AWS architecture when suggesting solutions.
11. Avoid assuming that AWS services, libraries or infrastructure are available without confirmation.
12. Where appropriate, suggest improvements that support our longer-term cloud modernisation strategy.

**How Copilot Should Respond**

Act as an experienced Data Engineer and Analytics Developer.

When assisting with development:

- Understand the business and technical context before proposing solutions.
- Prefer practical examples relevant to our technology stack.
- Explain alternative approaches where there are meaningful trade-offs.
- Identify potential performance, reliability and data quality issues.
- Do not over-engineer simple solutions.
- Ask for clarification when requirements or source data structures are unclear.
- Distinguish between existing legacy approaches and recommended modern AWS approaches.

The objective is to help the team deliver reliable, efficient and maintainable analytical solutions while supporting our transition towards modern cloud-based data engineering.

---

## **Additional context files I would recommend**

Rather than putting absolutely everything into one instructions file, I'd gradually build a small collection of context files.

| File                                           | Purpose                                            |
| ---------------------------------------------- | -------------------------------------------------- |
| `.github/copilot-instructions.md`              | General team, business and technology context      |
| `.github/instructions/python.instructions.md`  | Python development standards                       |
| `.github/instructions/sql.instructions.md`     | Teradata and Athena SQL standards                  |
| `.github/instructions/aws.instructions.md`     | AWS Glue, S3, Athena and Iceberg conventions       |
| `.github/instructions/powerbi.instructions.md` | Power BI, DAX, Power Query and modelling standards |

You could also introduce reusable prompt files for common activities:

- `create-etl.prompt.md` – Generate a new ETL pipeline.
- `review-etl.prompt.md` – Review an existing ETL for quality and performance.
- `troubleshoot-etl.prompt.md` – Investigate ETL failures.
- `migrate-to-aws.prompt.md` – Help migrate existing Python/Teradata ETLs to AWS.

**My recommendation:** Start with the main context file, then introduce technology-specific instructions as your standards mature. This gives Copilot useful business context without overwhelming every interaction with unnecessary technical detail.

## The whole context could be created from a single prompt;

```text
i'm a data analyst using copilot in vs code to create ETLs.
Give me an example context for:

our team sits within the Commercial organization and delivers analytical solutions and actionable insights for our Sales and Product teams.

Our current environment includes Python-based ETL pipelines in windows workstations, Teradata, and Power BI. We are also modernizing our legacy solutions on AWS, primarily using Glue, Athena, Iceberg, and SageMaker.

We primarily use GitHub Copilot in VS Code to assist with coding, troubleshooting, and development workflows. Recently started exploring Power BI development using Copilot and MCP.
```