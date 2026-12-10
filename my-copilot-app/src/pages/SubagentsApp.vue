<script setup lang="ts">
import { CopilotChat, CopilotKitProvider } from "@copilotkit/vue/v2";
// HARNESS: the Sub-agents page shows no Vue code: its only frontend code is React (components/agent-panel.tsx) and "Rendering a live delegation log" is empty; provider + chat from the quickstart.
</script>

<template>
  <!-- HARNESS: runtime-url -> harness runtime 8650 /subagents (the page step-1 agent.py, backend/pages/subagents/agent.py, on 8651) -->
  <CopilotKitProvider runtime-url="http://localhost:8650/subagents/api/copilotkit">
    <CopilotChat />
  </CopilotKitProvider>
</template>
