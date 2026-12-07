# 7.3.2 Configuring an MCP Server

For your Commercial Data & Analytics project, a simple example would be an MCP server that provides Copilot with access to your local ETL project files.

Since you're working on Windows with VS Code, I'd use a Windows project path.

## xample 1: Filesystem MCP server

File: `.vscode/mcp.json`

```json

{
  "servers": {
    "filesystem": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "C:\\DataProjects\\SalesETL"
      ]
    }
  }
}
```

This allows an MCP-compatible client to access files within the specified project directory, subject to the server's available tools and permissions.

For example, Copilot could use it to:
- Read Python ETL scripts.
- Examine SQL extraction queries.
- Inspect configuration files.
- Understand project structure.
- Read ETL documentation.

## Example 2: Multiple MCP servers

You could expand the configuration as your environment develops:

```json

{
  "servers": {
    "filesystem": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "C:\\DataProjects\\SalesETL"
      ]
    },
    "github": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-github"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "${input:github-token}"
      }
    }
  },
  "inputs": [
    {
      "type": "promptString",
      "id": "github-token",
      "description": "GitHub Personal Access Token",
      "password": true
    }
  ]
}
```

This illustrates two useful capabilities:

| MCP server | Purpose |
| Filesystem | Access local ETL project files |
| GitHub | Access GitHub repositories and related functionality |

The GitHub example requires a suitable token and the server package's supported permissions.

## Example 3: Potential future MCP integrations

For your technology stack, these are interesting areas to explore:

| MCP integration | Potential use |
| Filesystem | Inspect and navigate ETL projects |
| GitHub | Repository and source code access |
| AWS | Interact with supported AWS resources |
| Database | Query and inspect database schemas |
| Power BI | Explore semantic models and report metadata |

**Note** that these are integration ideas, not interchangeable ready-made server configurations. Check each server's implementation, authentication and permissions.

> **One important distinction:** Your original course example uses "mcpServers", which is a configuration format used by some MCP clients. VS Code's current mcp.json configuration uses "servers" at the root level, as shown above.