**English** | [Francais](README.fr.md) | [Espanol](README.es.md) | [Chinese](README.zh-CN.md) | [Japanese](README.ja.md) | [Russian](README.ru.md)

# Awesome MCP Servers

A practical guide to the Model Context Protocol ecosystem: what MCP is, how to **evaluate a server before you trust it**, and how to write your own in under 40 lines.

> The ecosystem moves fast. Names below are a dated snapshot (late 2026). Always check a server's repo activity before installing.

## What MCP is

MCP is an open protocol that lets an AI application (the client, such as an IDE or desktop assistant) talk to external capabilities (servers) through a standard interface. A server exposes:

- **Tools**: actions the model can call (run a query, create an issue)
- **Resources**: data the model can read (files, records)
- **Prompts**: reusable templates

Transports: **stdio** (local process, simplest) and **streamable HTTP** (remote servers, with authorization).

## Security first: an MCP server is code you run with your permissions

A server launched by your assistant can read what you can read. Treat install like adding a dependency with shell access.

| Check | Why |
|-------|-----|
| Who maintains it, activity, stars, issues | abandoned servers rot and get hijacked |
| Pin the exact version or commit | `npx -y pkg` fetches whatever is newest |
| Read the tool list and arguments | broad tools (shell, arbitrary SQL, any URL) are risky |
| Scope credentials to least privilege | read-only tokens, dedicated accounts, never your main one |
| Prefer read-only by default | write tools need human approval per call |
| Watch for prompt injection | tool results and fetched pages can contain instructions aimed at the model |
| Sandbox where possible | container, separate user, restricted filesystem |
| Observe its network behavior | a "local" server that phones home is a red flag; check with [Wiretap](https://github.com/aixisstudio/Wiretap) which hosts it contacts |

Never let one server's output flow unreviewed into another server's write tool (the "confused deputy" chain).

## Essential servers by use case

| Need | Server | Notes |
|------|--------|-------|
| Reference implementations | `modelcontextprotocol/servers` (Filesystem, Fetch, Git, Memory, Time, Sequential Thinking) | maintained examples; start here and read the code |
| Code hosting | GitHub's official MCP server | scope the token tightly |
| Browser automation / testing | Playwright MCP | powerful; run against test sites |
| Library documentation | Context7 | pulls up-to-date docs into context |
| Databases | vendor servers for Postgres, SQLite and others | use read-only credentials |
| Search / web | provider servers (search APIs) | results are untrusted content |
| Productivity | Slack, Linear, Notion and similar vendor servers | OAuth scopes decide the blast radius |
| QA / testing | [agent-qa](https://vostride.com) | Web/mobile testing with persistent memidex memory and validated self-improvement |
| Hiring & Jobs | [JobsPipe](https://docs.jobspipe.dev/ai-agents/mcp) | Remote MCP: search ATS-normalized job listings (`https://mcp.jobspipe.dev/mcp`) |
| Private AI model discovery | [SealedIn MCP](https://sealedin.ai/mcp) | no registration; read-only models, pricing and docs for a privacy-focused router with uncensored and abliterated routes; inference requires separate prepaid access |
| Payments & Travel | [IMBA Wallet Agent MCP](https://github.com/IMBAwallet/agent-mcp) | Keyless Docs MCP + Ed25519 prepaid Spend MCP for virtual Visa/MC cards, 150+ eSIMs & ~20k gift cards (zero crypto withdrawals) |
| Healthcare & public health | [Health Vietnam MCP](https://github.com/healthvietnam/healthvietnam.com) | Keyless Streamable HTTP MCP (`https://healthvietnam.com/mcp`, 12 read-only tools), 60 browser-private clinical calculators, 52 quiz methodologies, 134,700+ Vietnam BHYT facilities, and 5 `SKILL.md` skills across 15 languages; educational reference only (Zero-PHI) |

Prefer **official vendor servers** over random community forks when both exist.
## Write your own

[`server_example.py`](server_example.py) is a complete working server using the official Python SDK:

```
pip install "mcp[cli]"
python server_example.py
npx @modelcontextprotocol/inspector python server_example.py
```

It exposes two tools and one resource, with the secure defaults baked in: no shell, no arbitrary paths, bounded input, allowlisted resource names.

Design rules for good servers:

1. **Few, well-named tools** with precise descriptions. Models choose tools by description.
2. **Typed arguments with validation.** Reject, do not coerce.
3. **Return small, structured output.** Large dumps burn context and cost money.
4. **Idempotent and read-only where possible.** Mark destructive tools clearly.
5. **Clear errors** the model can act on.
6. **Log calls** (without secrets) so you can audit what the model did.

## Choosing a client

Claude Desktop and Claude Code, Cursor, Windsurf / Devin Desktop, VS Code with Copilot, and many open-source clients support MCP. Configuration is usually a JSON file listing the command to launch each server.

## Resources

- Specification and docs: modelcontextprotocol.io
- Reference servers: github.com/modelcontextprotocol/servers
- Inspector for debugging: `npx @modelcontextprotocol/inspector`

## Related from aiXis Studio

[awesome-ai-agents](https://github.com/aixisstudio/awesome-ai-agents) | [awesome-mcp-servers](https://github.com/aixisstudio/awesome-mcp-servers) | [rag-resources](https://github.com/aixisstudio/rag-resources) | [awesome-local-llm](https://github.com/aixisstudio/awesome-local-llm) | [llm-api-examples](https://github.com/aixisstudio/llm-api-examples) | **[Wiretap](https://github.com/aixisstudio/Wiretap)** - audit what your AI tools send out.
