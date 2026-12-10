<script setup lang="ts">
import { CopilotChat, CopilotKitProvider } from "@copilotkit/vue/v2";
import Canvas from "../components/interact/rendering/Canvas.vue"; // CHANGED: path (doc: ./components/Canvas.vue)
</script>

<template>
  <!-- CHANGED: runtime-url -> harness runtime 8650 /shared-state (doc: /api/copilotkit). The page shows no backend and says "the same agent" as Shared State (linked), so this uses the Shared State page agent (backend/pages/shared_state/agent.py, 8651) -->
  <CopilotKitProvider runtime-url="http://localhost:8650/shared-state/api/copilotkit">
    <div class="app-shell">
      <Canvas />
      <CopilotChat />
    </div>
  </CopilotKitProvider>
</template>
