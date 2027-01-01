# Findings: CopilotKit docs, AG2 + Vue

Open doc defects for https://docs.copilotkit.ai/vue/ag2 (Vue 3 + Vite frontend, AG2 Python backend). Page statuses come from the team QA doc (`team-testing-doc.docx`, AG2 > Guides (Vue) and AG2 > Quickstart); MCP Apps (✅) and Build with agents (N/A) are not in it and were set by the owner. No probes were run to set statuses, except for Sub-agents (2027-01-01, ❌ for the same gap as the other Vue harnesses, confirmed by the owner, overrules the team doc) and the Declarative pages (Components and surfaces + sub-pages, AG2 main sidebar, Vue tab), which have no team-doc row for AG2 Vue and were set from two probes each.
Stack: @copilotkit/vue 1.90.0, @copilotkit/runtime 1.90.0, @ag-ui/client 1.0.5, vue 3.5.46, vite 8.3.8, zod 4.6.7; ag2 1.4.0 (`ag2[ag-ui,openai]`), fastapi 0.165.0, uvicorn 0.55.0; Python 3.13.15, Node 24.21.0, npm 12.2.0; Microsoft Windows 11 Home Single Language. Docs: https://docs.copilotkit.ai/vue/ag2 (snapshot 2026-12-10); the Declarative pages: https://docs.copilotkit.ai/ag2/generative-ui/components (read 2026-12-10).

## Dev blockers

### [Render agent state in your app](https://docs.copilotkit.ai/vue/ag2/shared-state/rendering-in-app)
**#2 Team doc: ❌ Not Working.**
- **Doc:** "Ask the agent to mark the prototype item as done. The item's `data-done` changes to `true` on the canvas without a page reload." The page shows only the Vue canvas. For the agent it says "the same agent" and links Shared State, whose AG2 agent writes only `language` (via `set_language`).
- **Result:** team doc: not working. No agent on either page writes the canvas's `items`.

### [Sub-agents](https://docs.copilotkit.ai/vue/ag2/multi-agent/subagents)
**#9 The delegation log has no Vue code.**
- **Doc:** "On the frontend, the delegation log is a reactive render of the `delegations` slot" is followed by no code. "Track delegations with `agent.subscribe`" is React (`components/agent-panel.tsx`, `@copilotkit/react-core/v2`), and so are the Code tab's frontend files. `src/agents/subagents.py` also imports `._loop_cap` and `._state`, never shown.
- **Result:** the step-1 `agent.py` delegates (researcher, then writer, both finished; 2 of 2 backend runs, 2027-01-01), but the Vue app shows only the final reply, with no sign of a delegation. The log has to be written by hand for Vue.

## Minor notes

- **#1** [Tool Call Rendering](https://docs.copilotkit.ai/vue/ag2/generative-ui/tool-rendering): `WeatherToolCard.vue` reads `parameters.city`, but the page's `get_weather` takes `location`, so the card's heading stays empty (the result shows). The backend block ends after `get_weather` (no `Agent`, no server) and imports modules the page never shows (`tools`, `tools.types`, `._header_forwarding`, `._loop_cap`, `._request_context`); `python-dotenv` has no install step. Harness: `ADDED:` stand-ins and agent.
- **#3** Quickstart / all pages: the Vue quickstart sets up only `BuiltInAgent` (its callout says to use "your framework's quickstart" for an existing agent), and every guide page's `runtime-url="/api/copilotkit"` 404s on Vite (no proxy, no runtime for an AG2 agent shown). Harness: `server.agents.ts` + `backend/agent_server.py`.
- **#4** Prebuilt Components / Threads Drawer: `agent-id` "my-agent" / "support" that nothing registers (team doc note for Prebuilt Components).
- **#5** Threads Drawer / Headless Threads: need the CopilotKit Intelligence platform (team doc note); Headless Threads' `server.ts` uses `agent` and `verifyAppSession` without defining them.
- **#6** WebMCP: `OrderSearch.vue` calls `searchOrders()`, which the page never defines; stubbed in the harness.
- **#7** Shared State: the Vue `SharedWorkspace.vue` renders `notes` and writes `preferences.tone`, while the page's AG2 agent reads and writes only `language`; the `long_running_task` block is never added to an agent.
- **#8** HITL Overview: the agent's prompt tells the model to call the frontend tool `offerOptions`, but the Vue code registers `schedule_meeting`; the interrupt step's frontend is React only (`page.tsx`, `@copilotkit/react-core/v2`).
- **#10** Shared State / HITL / Sub-agents: every `agent.py` imports `fastapi` and needs `uvicorn`; the only install line (`pip install "ag2[ag-ui,openai]>=1.1.2"`, Sub-agents) lists neither, and no page says how to start the server.
- **#11** MCP Apps: `agents: { default: agent }` uses an undefined `agent`; the server URL is the `mcp.example.com` placeholder.
- **#12** Governed Actions: no agent shown; `handleApproval` calls `executeSideEffect`, never defined.
- **#13** Slots: two different snippets are both titled `SupportChat.vue`.

- **#14** [Components and surfaces](https://docs.copilotkit.ai/ag2/generative-ui/components): the Vue tab sets up only a `BuiltInAgent` (step 2); for an AG2 agent the page says only "Do step 3 only ... Your agent must pass the run's tools and context to its model" (no AG2 code). On that setup (AG2 `AGUIStream` agent) the step 4 prompt "Compare the Starter, Team, and Enterprise plans in a table" gets a question back ("Which product or service...?", also on [Transports](https://docs.copilotkit.ai/ag2/generative-ui/components/transports)); the table renders once the reader answers.
- **#15** [Surfaces](https://docs.copilotkit.ai/ag2/generative-ui/components/surfaces): `FeaturedProducts.vue` imports `../product`, `../shop-ui` and `./ProductRow.vue`, which the page never shows (`shop-ui` is on the next page, Catalogs); no product source is given, so "Show me cheap running shoes" gets a question back (budget / no catalog); with products in a follow-up the agent swaps the Featured Products row.
- **#16** [Catalogs](https://docs.copilotkit.ai/ag2/generative-ui/components/catalogs): `ProductCard`'s description says "Copy every value from a product of a tool result", but no page gives that tool; the products have to be given in the prompt.
- **#17** [State and actions](https://docs.copilotkit.ai/ag2/generative-ui/components/state-and-actions): two separate `src/shop-ui.ts` snippets (state + `bind`, then `functions` + `events`) for the same `ProductCard` must be merged by hand; `useCartStore` (`./cart-store`) is never shown, the snippets leave out the `z`, `createGenerativeUI` and `ProductCard` imports, and the page's `ProductCard.vue` never renders the bound `inCart`.
- **#18** [Adopt from A2UI](https://docs.copilotkit.ai/ag2/generative-ui/components/from-a2ui): the Vue "After" catalog uses `Airport`, `Arrow` and `z` without defining or importing them.
- **#19** [Standard catalog](https://docs.copilotkit.ai/ag2/generative-ui/components/standard-catalog) / [Components and surfaces](https://docs.copilotkit.ai/ag2/generative-ui/components): the Map note says "Run `npm install maplibre-gl`", which installs maplibre-gl 6.22.0 (npm latest), but `@copilotkit/vue` 1.92.0 declares `peerOptional maplibre-gl@"^5.0.0"`, so the install fails with ERESOLVE ("Conflicting peer dependency: maplibre-gl@5.24.1"). Harness: `maplibre-gl@^5.24.1` (CI run of 2026-12-10 failed at npm install on all shards).

## Build-only
