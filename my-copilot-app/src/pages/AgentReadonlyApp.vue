<script setup lang="ts">
import { CopilotChat, CopilotKitProvider } from "@copilotkit/vue/v2";
import WorkspaceContext from "../components/interact/readonly/WorkspaceContext.vue"; // HARNESS: path (doc: ./components/WorkspaceContext.vue)
</script>

<template>
  <!-- HARNESS: runtime-url -> harness runtime 8650 (doc: /api/copilotkit). The page shows no backend: "default" = the AG2 agent on 8651 (backend/agent_server.py) -->
  <CopilotKitProvider runtime-url="http://localhost:8650/api/copilotkit">
    <WorkspaceContext />
    <CopilotChat />
  </CopilotKitProvider>
</template>
