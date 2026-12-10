<script setup lang="ts">
import { CopilotKitProvider } from "@copilotkit/vue/v2";
import { standardUI } from "@copilotkit/vue/v2/generative-ui";
</script>

<template>
  <!-- CHANGED: doc runtime-url="/api/copilotkit" 404s on Vite; harness runtime 8650, /standard-catalog prefix = HttpAgent to the AG2 agent on 8651 /default (backend/agent_server.py). -->
  <CopilotKitProvider runtime-url="http://localhost:8650/standard-catalog/api/copilotkit" :generativeUI="{ ui: standardUI }">
    <slot />
  </CopilotKitProvider>
</template>
