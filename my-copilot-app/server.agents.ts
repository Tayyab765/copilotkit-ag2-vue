// HARNESS: the Vue quickstart (docs.copilotkit.ai/vue/ag2) only sets up BuiltInAgent; no Vue page shows a runtime
// that reaches an AG2 agent. This is the Vue quickstart's server.ts (createCopilotNodeListener) with HttpAgents in
// place of BuiltInAgent, one CopilotRuntime per path prefix, all to the AG2 agent server (backend/agent_server.py):
//   /api/copilotkit            -> 8651 /default   AG2 agent for every page that shows only frontend code
//   /<page>/api/copilotkit     -> 8651 /<page>/chat   the page's own agent.py (backend/pages/<page>/agent.py)
//   chat + threads prefixes    -> server.chat.ts
// Port 8650 (doc: 8200, QA-RULES §4).
import { createServer } from "node:http";
import { HttpAgent } from "@ag-ui/client";
import { CopilotRuntime } from "@copilotkit/runtime/v2";
import { createCopilotNodeListener } from "@copilotkit/runtime/v2/node";
import { chatListeners } from "./server.chat"; // HARNESS (chat pages): their runtimes, see server.chat.ts

const AG2_URL = process.env.AG2_URL ?? "http://localhost:8651"; // HARNESS: doc 8000 -> 8651
const AGENT_URL = `${AG2_URL}/default`;

function runtimeFor(url: string, extra: Record<string, unknown> = {}) {
  return new CopilotRuntime({
    ...extra,
    agents: {
      default: new HttpAgent({ url }),
      // HARNESS: Shared State uses agent-id "workspace", which nothing registers. Same agent under that name.
      workspace: new HttpAgent({ url }),
    },
  });
}

// prefix -> agent URL
const RUNTIMES: Record<string, string> = {
  "": AGENT_URL,
  "/mcp-apps": AGENT_URL,
  // Tool Call Rendering: the page's agent.py defines get_weather but builds no agent or server (its imports
  // are showcase modules the page never shows); the AG2 agent on /default stands in.
  "/tool-rendering": AGENT_URL,
  "/shared-state": `${AG2_URL}/shared-state/chat`,
  "/hitl": `${AG2_URL}/hitl/chat`,
  "/subagents": `${AG2_URL}/subagents/chat`,
  // Declarative generative UI pages (/ag2/generative-ui/components/...). Their Vue tabs set up a BuiltInAgent
  // (Components and surfaces, step 2); the page's own path for an existing setup is "Do step 3 only ... Your agent must
  // pass the run's tools and context to its model": the AG2 agent on /default (backend/agent_server.py), which forwards them.
  "/components": AGENT_URL,
  "/surfaces": AGENT_URL,
  "/catalogs": AGENT_URL,
  "/standard-catalog": AGENT_URL,
  "/state-and-actions": AGENT_URL,
  "/theming": AGENT_URL,
  "/transports": AGENT_URL,
  "/markdown-mode": AGENT_URL,
  "/from-a2ui": AGENT_URL,
};

const RUNTIME_OPTIONS: Record<string, Record<string, unknown>> = {};
// doc (MCP Apps, server.ts), the mcpApps block verbatim except the url. The doc's `agents: { default: agent }`
// uses an `agent` it never defines: the HttpAgent from runtimeFor() stands in.
RUNTIME_OPTIONS["/mcp-apps"] = {
  mcpApps: {
    servers: [
      {
        type: "http",
        url: process.env.MCP_URL ?? "https://mcp.excalidraw.com/mcp", // HARNESS: doc placeholder https://mcp.example.com/mcp; Excalidraw is the page's own example server
        serverId: "support-tools",
      },
    ],
  },
};

// doc (Transports, "Tool transport"): `generativeUI: true` on the CopilotRuntime, verbatim (the doc's
// app/api/copilotkit/route.ts is a Next.js file; this harness's runtime is this Node server).
RUNTIME_OPTIONS["/transports"] = { generativeUI: true };

const listeners = Object.entries(RUNTIMES)
  .sort((a, b) => b[0].length - a[0].length)
  .map(([prefix, url]) => ({
    prefix,
    listener: createCopilotNodeListener({
      runtime: runtimeFor(url, RUNTIME_OPTIONS[prefix]),
      basePath: `${prefix}/api/copilotkit`,
      cors: true,
    }),
  }));

listeners.unshift(...chatListeners); // HARNESS (chat pages): before the "" fallback

const port = Number(process.env.PORT ?? 8650);

createServer((req, res) => {
  const hit = listeners.find((l) => (req.url ?? "").startsWith(`${l.prefix}/api/copilotkit`));
  if (!hit) {
    res.statusCode = 404;
    res.end("not found");
    return;
  }
  return hit.listener(req, res);
}).listen(port, () => {
  console.log(`Copilot Runtime listening at http://localhost:${port}/api/copilotkit`);
});
