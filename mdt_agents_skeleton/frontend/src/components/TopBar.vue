
<template>
  <div class="toolbar">
    <div class="logo">MDT<span>Collab</span></div>
    <div style="display:flex; align-items:center; gap:12px;">
      <span class="small">连接状态：</span>
      <span :class="['badge', connected ? 'online':'warn']">{{ connected ? '已连接' : '未连接' }}</span>
      <a class="link" href="https://arxiv.org/abs/2503.13856" target="_blank">论文</a>
      <a class="link" href="http://localhost:8000/health/" target="_blank">后端健康</a>
    </div>
  </div>
</template>
<script setup>
import { storeToRefs } from 'pinia'
import { useMDTStore } from '../store'
const store = useMDTStore()
const { connected } = storeToRefs(store)
</script>
