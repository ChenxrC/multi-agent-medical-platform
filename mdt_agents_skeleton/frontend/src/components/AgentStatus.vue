
<template>
  <div style="padding:16px;">
    <div style="font-weight:600; margin-bottom:8px;">Agent 面板</div>
    <div class="col scrolly" style="max-height: calc(100vh - 220px);">
      <div v-for="(a, name) in agents" :key="name" class="row" style="align-items:center; justify-content:space-between; border-bottom:1px dashed var(--border); padding:10px 0;">
        <div style="display:flex; align-items:center; gap:10px;">
          <div style="width:8px; height:8px; border-radius:50%;"
            :style="{ background: dot(a.status) }"/>
          <div style="font-weight:500;">{{ name }}</div>
        </div>
        <span class="small">{{ a.status }}</span>
      </div>
    </div>
  </div>
</template>
<script setup>
import { storeToRefs } from 'pinia'
import { useMDTStore } from '../store'
const store = useMDTStore()
const { agents } = storeToRefs(store)

function dot(s){
  if(s==='active') return 'var(--success)'
  if(s==='warn'||s==='error') return 'var(--warning)'
  return 'var(--muted)'
}
</script>
