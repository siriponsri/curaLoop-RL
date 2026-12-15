# MCP and connector strategy

## Reuse foundations

Reuse [FastMCP OpenAPI conversion](https://gofastmcp.com/docs/integrations/openapi) and [proxy facilities](https://gofastmcp.com/docs/servers/providers/proxy) where they fit the existing services. FastMCP's documentation explicitly recommends curated interfaces for complex APIs. Use [ToolUniverse MCP support](https://zitniklab.hms.harvard.edu/ToolUniverse/guide/building_ai_scientists/mcp_support.html) for a selected scientific catalog. Keep optional BioMCP/BioContextAI integrations subordinate to concrete capability gaps.

The observed CuraLoop MCP transport already implements a bounded cached-metadata stdio subset. Preserve its protocol and legacy behavior. Add a new client/facade module for external tools; verify compatibility rather than replacing the old implementation in place. No native PTP MCP server was established by the inspected entry points; the proposed facade would be new integration work.

## Proposed capability stages

| Stage | Capability group | Release rule |
|---|---|---|
| Design package | Schemas and illustrative examples | Static validation only; no connector execution |
| First bridge | Import approved patent projection; inspect permitted evidence; propose entity links | Explicit export purpose, hashes and field allowlist |
| Scientific product | Identity, activity, assay metadata, deterministic structure checks | Named task contracts, provenance, current session budget |
| Later PTP reads | Existing approved results, lineage metadata and receipts | Rights-aware facade; exclude direct source/history/raw corpus surfaces |
| Later jobs | New search/session creation; submit/status/cancel/collect specific owned jobs | Separate execution release, idempotency and budget scope |
| Future team/cloud | Remote providers and team destinations | Current authentication, data boundary and delivery authorization |

## Capability descriptor

Every entry records namespace, operation, input/output schema, implementation status, authority class, effects, permitted purpose, evidence types, cost/time hints, timeout/cancel support, provider/version, and which task contracts were actually validated. Cost hints may be unknown or estimated; they are not settled measurements.

Discover a small eligible candidate set for the current task instead of loading every tool schema into the prompt. Filter by required inputs, purpose, execution authority and scientific compatibility before policy choice. The controller cannot make a disallowed action eligible by assigning it a high value.

## Conversion is not validation

Schema conversion handles interface shape. Domain adapters still preserve units, relation qualifiers, pagination, versioned identifiers and source context. A JSON-valid response can still be incomplete or scientifically unsuitable. Keep transport conformance, adapter integration and scientific task validation as separate acceptance records.

The official [MCP Registry overview](https://github.com/modelcontextprotocol/registry/blob/main/docs/modelcontextprotocol-io/about.mdx) describes namespace authentication and metadata hosting, with broader ecosystem security scanning. Registry listing is not scientific certification. Current FastMCP proxy behavior also requires deliberate credential/header and backend-session configuration.

## Explicit exclusions for this project

Do not mirror CuraLoop historical-study routes or generic mutations. Do not expose PTP local_research source/history exports as if they were product-display exports. Do not register private filesystem roots, sealed evaluators, SSH, arbitrary shell execution or entire training directories as general tools. These exclusions follow concrete repository boundaries, not an assumption that all MCP tools are unsafe.
