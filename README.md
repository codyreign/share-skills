# Share-Skills

**Turn a vague request to share your expertise into a complete, portable skill bundle and a single agent setup prompt.**

Share-Skills is a small open-source methodology and offline helper toolkit for sharing useful agent workflows without assuming the recipient has access to your machine, accounts, private repositories, or tools.

Try natural-language requests:
- “Share my art skills with a friend.”
- “Give another Codex the 3D modeling workflow we've learned.”
- “Teach another agent our code review and testing techniques.”
- “Share everything needed to reproduce my video workflow, but never enable automatic posting.”

The skill searches relevant catalogs and related evidence, clarifies important ambiguity, checks required dependencies and gaps, and prepares a self-contained recipient prompt. The optional helpers rank local skill metadata, validate a reviewed staging manifest, check linked-file closure, screen obvious private identifiers, assemble an archive, and produce SHA-256 receipts. The agents, not the lexical search helper, decide relevance and ask questions.

## Install: one prompt

Paste [INSTALL-PROMPT.md](INSTALL-PROMPT.md) into your own Codex or supported Dot/agent session. It asks the agent to inspect the repository, validate and install the skill using the host's documented capability, and add a short relevant-task routing instruction only as needed and authorized. It explicitly tests fresh-session discovery and fallback. **Do not run arbitrary third-party installers.** No account connection, automatic posting, or external sharing is needed.

For Codex CLI/Desktop, the skill folder is [skills/share-skills](skills/share-skills/). Copy inspected contents to the host's documented user skills location (usually CODEX_HOME/skills or ~/.codex/skills) without overwriting unrelated skills. For Dot, use the supported personal/cloud skill mechanism or connected-device catalog if available; if unavailable, use the prompt and say what remains unverified. A filesystem installation cannot guarantee that every host loads a skill.

## Workflow

1. Interpret intent: the recipient need not remember a command; natural phrasing triggers discovery.
2. Start with related skill metadata and current project evidence. For “art,” discover illustration, UI, animation, video and 3D candidates before asking a useful narrowing question if needed.
3. Ask targeted questions when important information changes scope, rights or setup; continue safe independent discovery. Build a coverage map for the agreed goal and prerequisites.
4. Stage **only reviewed shareable** information, portable definitions, essential scripts and dependencies/fallbacks. Respect licenses, privacy and the recipient's choices.
5. Build one complete onboarding prompt; optionally ZIP the exact portable files. Validate structure, linked files, source provenance and behavior before sending it to the owner.
6. Recipient verifies actual installation and a fresh relevant session, an unrelated task and absent-tool fallback. Report gaps plainly.

## Optional command-line helpers

Python 3 standard library only; no dependencies or network access.

```text
python skills/share-skills/scripts/discover_skills.py "share my art skills" --root /path/to/your/skills
python skills/share-skills/scripts/build_share_bundle.py --stage /path/to/reviewed-staging --out /path/to/new-output
python -m unittest discover -s tests -v
```

The discovery output contains local review paths: keep it private. See [the manifest format](skills/share-skills/references/handoff-format.md) for the reviewed staged file list. The builder is deliberately conservative, not a substitute for human rights/security/privacy review. It does not read arbitrary paths, install anything, upload data, or start agents. The ZIP and prompt contain only the staged, explicitly listed inputs. Do not copy proprietary or unapproved materials.

## What is *not* guaranteed

Lexical ranking is only a candidate signal, not semantic completeness. Use native catalogs and agent judgment, verify exact sources and ask about uncertainty. Structural validation and hashes prove file integrity, not quality of an agent's decisions, fresh-session availability, or safety of every included dependency. Confirm these on the recipient’s actual host. Avoid broad permissions, automatic downloads, account automation or costly setup.

Open knowledge, careful evidence, and respect for privacy and creator rights help people learn together. Contributions and improvements are welcome.

MIT license for this project's original code and documents. Third-party linked skills/tools retain their own terms.

## All skills and updates

Share an explicitly scoped complete inventory in bounded bundles. Share updates using the prior delivered manifest and per-file hashes. Recipients compare against their existing skills, skip identical files, stage updates, preserve customizations and reconcile conflicts. No sender-side permissions or automatic publishing are transferred.
