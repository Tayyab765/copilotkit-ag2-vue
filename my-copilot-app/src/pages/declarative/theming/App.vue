<script setup lang="ts">
import { CopilotKitProvider } from "@copilotkit/vue/v2";
import { standardUI, type GenerativeUITheme } from "@copilotkit/vue/v2/generative-ui";

const theme: GenerativeUITheme = {
  "--a2ui-color-accent": "#d97706",
  "--a2ui-font-family": "Inter, sans-serif",
  "--a2ui-radius-md": "10px",
};
</script>

<template>
  <!-- CHANGED: doc runtime-url="/api/copilotkit" 404s on Vite; harness runtime 8650, /theming prefix = HttpAgent to the AG2 agent on 8651 /default (backend/agent_server.py). -->
  <CopilotKitProvider runtime-url="http://localhost:8650/theming/api/copilotkit" :generativeUI="{ ui: standardUI, theme }">
    <slot />
  </CopilotKitProvider>
</template>
