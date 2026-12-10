#!/usr/bin/env bash
# HARNESS: starts AG2 + Vue on its harness ports (QA-RULES §4: never 3000/8000).
#   8651 AG2 agent server (backend/agent_server.py: /default + each page's own agent.py; the Vue quickstart shows none)
#   8650 runtime (my-copilot-app/server.agents.ts; doc: 8200), one CopilotRuntime per path prefix
#   8652 the Vue quickstart's own server.ts (BuiltInAgent; doc: 8200), used by the quickstart route only
#   5240 Vite (doc: 5173)
# Keys: backend/.env (OPENAI_API_KEY), my-copilot-app/.env.intelligence (CPK_INTELLIGENCE_API_KEY, threads pages). Names in .env.example.
cd "$(dirname "$0")"
mkdir -p logs
(cd backend && uv run --env-file .env uvicorn agent_server:app --port 8651 > ../logs/backend-8651.log 2>&1) &
cd my-copilot-app
(PORT=8650 npx tsx server.agents.ts > ../logs/runtime-8650.log 2>&1) &
# HARNESS: Vue quickstart: its own server.ts verbatim (BuiltInAgent), port 8200 -> 8652 via the doc's PORT override
(PORT=8652 npx tsx --env-file=../backend/.env server.ts > ../logs/runtime-8652.log 2>&1) &
(npm run dev > ../logs/vite-5240.log 2>&1) &
wait
