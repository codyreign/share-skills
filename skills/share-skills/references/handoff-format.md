# Portable handoff format

Use this skill for a request like "share our video creation workflow" or "give a friend all agent-team skills." Your deliverable is a complete prompt the recipient pastes once, plus optional files to reduce repeated context.

## Source-to-target map

Make a local-only source ledger: relevant skill name, actual current revision/hash, location (never disclose private local path), dependency chain, tested scope, license, owner share permission, validation notes. A target manifest contains sanitized capability names, original/public links (only when safe), installed host type, required versus optional dependencies, current restrictions, setup/validation and alternatives. Include a standalone skill definition for each necessary capability. Deduplicate and preserve conflicting instructions only after reconciling actual intent; the recipient explicitly controls their own settings.

## Prompt structure

1. Desired outcome and trigger (one natural-language request can lead to multiple named skills); target hosts, current constraints and explicit no-automation/permission restrictions.
2. Discover installed versions and actual supported catalogs, primary official docs if current settings matter. Source/rights/security review before downloads; avoid bulk installers. Use existing tools if available, safe manual fallbacks otherwise.
3. Create or install reviewed skill folders in the recipient's own documented skill location; preserve backups, avoid name collisions, do not copy the sender's identity/account/device.
4. Complete definitions, essential reference notes, scripts and minimal examples. If optional dependency unavailable, explain how to reconstruct the useful method or use fallback. Do not copy unapproved code, private files or decorative references.
5. Persistence: concise relevant-task route in supported user-level AGENTS.md for Codex only if recipient agrees; for Dot, use supported skill editor/catalog/connected environment, verify actual discovery in that host. If a persistent Dot skill cannot be created, provide a capability availability note and portable prompt rather than claiming it is active. No private settings replication.
6. Fresh-session test: one positive, one negative/unrelated, one blocked dependency case. Verify exact active skills and representative result; record actual supported tools, test outcomes, performance, and gaps. No instruction can guarantee a platform will load or execute a skill when the host doesn't support it. A skill is not permission, no blind expansion.
7. End with instructions to report validated installation, invocation examples and failure states; no ongoing mutating jobs scheduled as a side effect.

## Staged builder manifest

Stage only reviewed distributable UTF-8 text. Include relative paths under skills/<name>/, their source/license descriptions, and JSON manifest.json, for example:

```json
{
  "topic": "Useful agent-team collaboration",
  "recipient": "Codex and Dot, portable",
  "constraints": ["No automatic external messages or permission expansion"],
  "dependencies": [{"name":"Native collaboration","status":"conditional","source":"Official current host documentation","fallback":"Single coordinator with scoped handoffs"}],
  "files": [
    {"path":"skills/team-coordination/SKILL.md","license":"Original portable guidance approved for sharing"}
  ],
  "reviewed_for_sharing":true
}
```

Then run build_share_bundle.py --stage ABSOLUTE_REVIEWED_STAGE --out NEW_EMPTY_OUTPUT. Output contains a self-contained Markdown onboarding prompt, optional ZIP, and SHA-256 manifest. The script does not prove rights/privacy or skill semantics; review is required. Scans are best-effort leak detection, never a substitute for reading. Reject unknown file types and references not included in the manifest, or explicitly document public optional references in content. For large files include a safe verified public reference, do not embed huge binaries.

## Prior examples and lessons

A six-skill social pack and five-skill team pack were delivered as one self-contained prompt each. The social pack deliberately excluded automatic posting, accounts and private brand assets, and included local QA/analytics helper source. Both validated structure; helper behavior was tested with synthetic input. Team methodology was separated from actual experimentally qualified runtime; the recipient still needs to verify tools on their own host. The sender did not install either on a third party's device. Reuse these principles without copying identities or private data.
