<script setup lang="ts">
import { CopilotKitProvider } from "@copilotkit/vue/v2";
import AgentExperience from "./components/AgentExperience.vue";
</script>

<template>
  <!-- HARNESS: doc runtime-url="/api/copilotkit" 404s on Vite; harness runtime 8650, /tool-rendering prefix = the AG2 agent on 8651. -->
  <CopilotKitProvider runtime-url="http://localhost:8650/tool-rendering/api/copilotkit"><AgentExperience /></CopilotKitProvider>
</template>
