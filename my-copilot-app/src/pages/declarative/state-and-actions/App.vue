<script setup lang="ts">
// ADDED: the page gives no provider; the one from Catalogs (`:generativeUI="{ ui: shopUI }"`), with <slot />.
import { CopilotKitProvider } from "@copilotkit/vue/v2";
import { shopUI } from "./shop-ui";
</script>

<template>
  <!-- CHANGED: harness runtime 8650, /state-and-actions prefix = HttpAgent to the AG2 agent on 8651 /default (backend/agent_server.py). -->
  <CopilotKitProvider runtime-url="http://localhost:8650/state-and-actions/api/copilotkit" :generativeUI="{ ui: shopUI }">
    <slot />
  </CopilotKitProvider>
</template>
