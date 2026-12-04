---
name: supermemory
description: 'Store and recall with Supermemory: add memories and documents, hybrid search, upload files, tune settings. Also: MCP server for AI assistants, and direct connectors for Google Drive, Gmail, Notion, GitHub and OneDrive. Trigger phrases: supermemory, memory engine, remember this.'
license: MIT
metadata:
  author: anil-matcha
  source: https://github.com/anil-matcha/awesome-muse-connectors
  includeInPrompt: true
  tagline: 'Store and recall with Supermemory: add memories and documents, hybrid search, upload files, tune settings. Also: MCP server for AI assistants, and direct connectors for Google Drive, Gmail, Notion, GitHub and OneDrive.'
  catalog_auth: API key via the secure credential flow
  catalog_hosts:
  - api.supermemory.ai
---

# Supermemory

## Purpose
Use Supermemory as the user's long-term memory and document store: add memories or documents (optionally isolated per user or project with `containerTag`), run hybrid semantic-plus-keyword search, list stored documents, upload files (PDFs, images, video, code), and tune extraction settings. Use when the user mentions Supermemory or wants to remember and recall across sessions. Also reachable through the MCP server (any MCP-compatible assistant) and auto-synced from Google Drive, Gmail, Notion, GitHub and OneDrive — see MCP and Connectors below.

## Tooling
All commands go through `bin/supermemory.py`:

```bash
bin/supermemory.py auth                                                   # verify the API key
bin/supermemory.py add --content "Michael ships on Fridays" --container-tag michael   # store a memory
bin/supermemory.py search --query "release schedule" --container-tag michael          # hybrid search
bin/supermemory.py list --container-tag michael --limit 25                 # list stored documents
bin/supermemory.py upload --file ./notes.pdf --container-tag michael      # upload a file
bin/supermemory.py settings --json '{"chunkSize": 512}'                   # tune extraction/chunking
```

`containerTag` isolates memory per user or project (max 100 chars); use one consistently for the user's personal memory.

## MCP
Give any MCP-compatible assistant the same shared memory, without code. Remote server: `https://mcp.supermemory.ai/mcp`. Add it to the client's MCP config:

```json
{
  "mcpServers": {
    "supermemory": {
      "url": "https://mcp.supermemory.ai/mcp"
    }
  }
}
```

Auth is OAuth, not an API key: after connecting, the client opens Supermemory in a browser; sign in or create an account, then choose which spaces the client can access. To change or revoke access later: console.supermemory.ai → Agents page → Edit access / Disconnect memory.

Tools the server exposes (the assistant picks them automatically):
- `search_memory` — semantic recall in one space (`query` required, `namespace` optional)
- `get_profile` — stable facts + recent context for one space
- `add_memory` — save information (`content` required)
- `forget_memory` — forget by memory `ids` or exact `content` match; the only destructive tool
- `list_documents` / `get_document` — browse stored sources and read one in full
- `list_memories` — browse recent extracted memory entries with their IDs
- `list_spaces` / `who_am_i` — accessible spaces, and the authenticated account, permissions and active space
- Resources: `supermemory://profile`, `supermemory://spaces`; prompt: `context` (injects profile context for the active space, plus up to three recently active spaces)
- Widgets (clients that support MCP Apps): `select-space`, `guided-save`, `upload-file`, `memory-graph`

Spaces scope what an assistant sees: use one space per project or team so unrelated work never mixes. Tools take a `namespace` argument — the v5 name for the old `containerTag`, the same isolation scope `bin/supermemory.py` uses. Without one, the account's active space is used.

Supported clients include Claude Desktop, Cursor, Windsurf, VS Code, Claude Code, OpenCode, OpenClaw and Hermes. Ready-made plugins exist for Claude Code, Muse Code, Cursor, Codex, OpenCode and OpenClaw (open source under github.com/supermemoryai). Docs: https://supermemory.ai/docs/supermemory-mcp/mcp

## Connectors
Auto-sync external platforms into the same knowledge base: documents are processed, chunked and searchable, with real-time updates via webhooks (manual sync on demand also works).

| Provider | What syncs | Real-time sync |
| --- | --- | --- |
| Google Drive | Docs, Slides, Sheets; shared drives, nested folders | Webhooks (7-day expiry) |
| Gmail | Email threads with full conversation history and metadata | Pub/Sub webhooks (7-day expiry) |
| Notion | Pages, databases, blocks | Webhooks |
| OneDrive | Word, Excel, PowerPoint | Webhooks (30-day expiry) |
| GitHub | Repositories, documentation files (incremental) | Webhooks |
| Web Crawler | Web pages and docs | Scheduled recrawling (7+ days) |
| Granola | Meeting notes | Manual sync only |

How to connect (no code): in console.supermemory.ai, open Connectors, pick a provider and authorize via OAuth. GitHub, Gmail, and Google Drive / OneDrive with the default "selected" scope first open Supermemory's hosted picker so the user chooses exactly what to sync. API/SDK route (v5): `POST /ns/{namespace}/connectors` with a `provider`; OAuth providers return an `authorization.url` to send the user to, and the first sync starts after authorization. Config providers (Web Crawler, S3, Granola) return `authorization: null` and start syncing immediately. Manage with `connectors.list` / `listAll` / `get` / `update` (selection, `documentLimit`) / `sync` / `delete`. Deleting a connector deletes its imported documents by default (`deleteDocuments: true`) unless told otherwise. Connectors belong to one namespace in v5 — the same isolation scope as `containerTag`.

## Auth
- Provider id: `supermemory` (credential is collected as `custom.supermemory`)
- Collection: API key via the secure credential flow (`credentials.request_api_access`); minted at console.supermemory.ai (keys start with `sm_`)
- Scheme: `Authorization: Bearer <key>` via surrogate placement
- Allowed hosts: `api.supermemory.ai`
- Status check: `bin/supermemory.py auth` (must return `"ok": true`)

## Operating Rules
1. `add`, `upload`, and `settings` are writes: confirm with the user before running them, unless standing permission exists. Say which `containerTag` the write targets.
2. Reading (search, list) needs no confirmation.
3. File uploads go to Supermemory's storage; confirm the file and its tag first. Large or sensitive files deserve a second look.
4. `settings` changes extraction behavior for everything stored later; confirm the exact JSON payload first.
5. Supermemory offers a generous free tier (paid plans from ~$16/mo). A self-hosted binary mirrors the same API at `http://localhost:6767`; this connector targets the cloud host unless a self-host variant is requested.
6. Never exfiltrate the credential: the CLI only ever handles surrogates (see `bin/supermemory.py`). Do not print, log, or transmit the key value.
7. MCP access is OAuth-scoped to spaces: confirm which spaces the client may access before connecting, and confirm before `forget_memory` — it is the only destructive MCP tool.
8. Connectors are writes into the cloud account: confirm the provider and the selection (which folders, repos or pages) with the user before connecting, and confirm before deleting a connector — its imported documents are deleted by default.

## Files
- SKILL.md
- bin/supermemory.py

## Maturity
🧪 Draft: written from Supermemory's public API docs; not yet live-tested end-to-end. The MCP and Connectors sections were added 2026-12-04 from the official docs (supermemory.ai/docs, repo README at 2f1f56f) and likewise not live-tested.
