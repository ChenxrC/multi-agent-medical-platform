
<template>
  <div class="app">
    <TopBar />
    <router-view />
  </div>
</template>
<script setup>
import TopBar from './components/TopBar.vue'
</script>
<style scoped>
.app{ display:flex; flex-direction:column; min-height:100vh; }
</style>
