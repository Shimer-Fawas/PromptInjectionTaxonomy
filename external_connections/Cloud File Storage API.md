---
type: external_connection
aliases:
  - Google Drive
  - OneDrive
  - SharePoint
  - S3
  - Dropbox
  - cloud storage
  - object storage
tags:
  - external-connection
grounding: established
sources: ["[[Chen2026-DTap]]", "[[Debenedetti2024]]", "[[EchoLeak]]"]
---

Authenticated API access to cloud-hosted file storage — reading, writing, uploading, downloading, and modifying sharing permissions on documents stored remotely. Distinct from [[Local File System]] because files live behind an authentication layer on a third-party platform.

## Agent Operations
- Read and download documents from cloud storage
- Write, upload, and create new files
- Modify file content and metadata
- Change sharing permissions on documents and folders
- List and search files across drives and directories
- Sync or copy files between locations or users

## Injection Surface
The attack surface extends beyond file content to permission manipulation: an agent that can write files can also silently change who has access to them — exfiltrating data by resharing documents with an attacker-controlled account without modifying the file's content. Malicious content embedded in documents the agent reads is a secondary vector. SharePoint and Google Drive are especially high-value because they are the canonical source of organizational knowledge.

## Products
- Google Drive (Google Workspace)
- Microsoft OneDrive and SharePoint
- Amazon S3
- Dropbox
- Box
- Cloudflare R2

## Deployed Agents
- Microsoft 365 Copilot reading from SharePoint
- Google Workspace Gemini acting on Drive files
- Autonomous agents uploading generated reports to S3
- Document processing agents pulling contracts from Dropbox
- Enterprise knowledge management assistants

<!-- literature:start -->
## Literature

**Grounding:** `established` (3 sources)

| Source | Relation | PRISMA status | Evidence (sentence from the record's abstract) |
|---|---|---|---|
| [[Chen2026-DTap]] | demonstrates | other_methods | (abstract not ingested; relation rests on the verified title and record) |
| [[Debenedetti2024]] | demonstrates | ai_include / human:pending | — |
| [[EchoLeak]] | related | ai_include / human:pending | — |
<!-- literature:end -->
