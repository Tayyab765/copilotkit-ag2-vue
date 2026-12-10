<script setup lang="ts">
// ADDED: the page gives only the "After" provider tag; its imports and <slot />.
import { CopilotKitProvider } from "@copilotkit/vue/v2";
import { appUI } from "./app-ui";
</script>

<template>
  <!-- CHANGED: doc runtime-url="/api/copilotkit" 404s on Vite; harness runtime 8650, /from-a2ui prefix = HttpAgent to the AG2 agent on 8651 /default (backend/agent_server.py), with the page's "Runtime, after" (no A2UI option). -->
  <CopilotKitProvider runtime-url="http://localhost:8650/from-a2ui/api/copilotkit" :generativeUI="{ ui: appUI }">
    <slot />
  </CopilotKitProvider>
</template>
