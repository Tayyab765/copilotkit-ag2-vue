# AG2 + vue harness

<!-- GENERATED from registry.json by 2-shared/qa-kit/registry.py. Do not edit: change the registry entry. -->

Docs QA harness for CopilotKit + AG2 (vue): https://docs.copilotkit.ai/vue/ag2. One route per doc page, doc code verbatim, one clip per working page. The goal is to find doc defects; fixes that hide one are banned.

## Rules

`.qa/` is the vendored copy of the shared tooling and rules (written by the sync script; never edit it here). Only the core is always loaded; open the pack for the job at hand.

@.qa/rules/CORE.md

- Building or changing a page, probing, findings: [.qa/rules/packs/build.md](.qa/rules/packs/build.md)
- Recorder actions and clips: [.qa/rules/packs/clip.md](.qa/rules/packs/clip.md)
- Doc drift and versions: [.qa/rules/packs/drift.md](.qa/rules/packs/drift.md)

Every clip is watched by a person before it is uploaded. Never review, score or summarise a recorded clip, and never build anything that does.

## This harness

- Ports (never 3000 / 8000):
  - **5240**: frontend (Vite; doc: 5173)
  - **8650**: runtime (my-copilot-app/server.agents.ts, one CopilotRuntime per path prefix; doc: 8200)
  - **8651**: AG2 agent server (backend/agent_server.py): /default + each page's own agent.py at /<page>/chat
  - **8652**: the Vue quickstart's own server.ts (BuiltInAgent, quickstart route only; doc: 8200, via PORT)
- Keys: `OPENAI_API_KEY`, `CPK_INTELLIGENCE_API_KEY`. Names in `.env.example`; values in gitignored env files locally and GitHub secrets in CI. Never print or commit them.
- Copied from openai-agents-python/vue; the Vue pages' frontend code is the same doc text as ms-agent-python/vue, so those page roots were taken from it. The agents are AG2 (backend/), not OpenAI Agents SDK.
- Status of every page comes from the team doc (2-shared/team-doc/team-testing-doc.docx, AG2 > Guides (Vue)); MCP Apps (✅) and Build with agents (N/A) are not in it and were set by the owner.
- The Vue quickstart is the generic BuiltInAgent setup (my-copilot-app/server.ts, 8652); every other page runs on server.agents.ts (8650), whose HttpAgents reach backend/agent_server.py (8651): /default for frontend-only pages, the page's own agent.py for Shared State, HITL and Sub-agents.
- The doc's ports 5173 / 8200 / 8000 are overridden.
- Env files: `backend/.env` (`OPENAI_API_KEY`), `my-copilot-app/.env.intelligence` (`CPK_INTELLIGENCE_API_KEY`, Threads pages).
- `vite` dev never type-checks: `vue-tsc` / `vite build` errors are build-only findings.
- The Declarative pages (Components and surfaces + 8 sub-pages) live under /ag2/generative-ui/components with Vue tabs (not under /vue/ag2): their `docPath` is a full URL. They run on the AG2 agent on 8651 /default through the runtime's per-page prefixes, the page's own path for an existing setup ("Do step 3 only"), not its step 2 BuiltInAgent.
- Start everything: `bash start-all.sh`. Recorder: `autorecorder/` (`npm run record -- --pages=<id>`, `doctor`); `autorecorder/core/` is generated, never edited here.
- `assignment.json` is the single record per page: status, findings, and for a working page its clip.

## Working from this repo alone

The rules mention files of the pipeline workspace (`registry.json`, `2-shared/qa-kit/sync.sh`, `registry.py`, `3-output/`). Without that workspace:
- Shared tools are in `.qa/`: `python .qa/pages/deliver.py`, `node .qa/tools/drift.mjs`, `npx tsx ../.qa/tools/probe.mts` (from `autorecorder/`).
- Put downloaded CI runs and approved clips in `out/<YYYY-MM-DD>/runs/` and `out/<YYYY-MM-DD>/deliver/` (gitignored), in place of `3-output/<date>/`.
- Ports, CI settings, the rules and `autorecorder/core/` are set in the pipeline workspace: never edit them here; ask the owner.
