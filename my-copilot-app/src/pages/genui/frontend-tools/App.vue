<script setup lang="ts">
import { CopilotKitProvider } from "@copilotkit/vue/v2";
import DashboardAgent from "./components/DashboardAgent.vue";
</script>

<template>
  <!-- HARNESS: doc runtime-url="/api/copilotkit" 404s on Vite (no proxy shown); harness runtime on 8650 (AG2 agent on 8651). -->
  <CopilotKitProvider runtime-url="http://localhost:8650/api/copilotkit">
    <DashboardAgent />
  </CopilotKitProvider>
</template>
