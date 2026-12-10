# copilotkit-ag2-vue: CopilotKit docs QA (AG2, Vue)

QA harness for https://docs.copilotkit.ai/vue/ag2. Every reachable doc page has a route in a real Vue 3 + Vite app with the doc's snippets pasted **verbatim**; every page that works as documented gets a clip of a reader following it. Defects are listed in [FINDINGS.md](FINDINGS.md). The only allowed edits are marked `CHANGED:`, `ADDED:` or `HARNESS`.

## Layout

```
backend/         AG2 agents over AG-UI (FastAPI, uv): agent_server.py on 8651 serves /default (frontend-only pages)
                 and each page's own agent.py (backend/pages/<page>/agent.py) at /<page>/chat
my-copilot-app/  Vite app (5240), one root per doc page (src/App.vue routes by path, src/pages/<Page>App.vue);
                 runtime server.agents.ts (8650, one CopilotRuntime per path prefix); the quickstart's own server.ts (8652)
autorecorder/    clip recorder (config/pages.config.ts, actions/); films only ✅ pages
doc-snapshot/    docs snapshot used by the drift check
assignment.json  per-page status, findings and clip links
start-all.sh     starts every server on the harness ports (never 3000 / 8000)
```

## Run

1. `backend/.env`: `OPENAI_API_KEY=...`; for the threads pages `my-copilot-app/.env.intelligence`: `CPK_INTELLIGENCE_API_KEY=...` (see `.env.example`).
2. `cd backend && uv sync`, `cd my-copilot-app && npm install`, `cd autorecorder && npm ci`, then `bash start-all.sh`.
3. Open http://localhost:5240 (quickstart) or http://localhost:5240/<route>.
4. Film a working page: `cd autorecorder && npm run record -- --pages=<page-id>`.
