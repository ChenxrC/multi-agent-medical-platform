
<template>
  <div>
    <div style="font-weight:600; margin-bottom:8px;">引用与证据</div>
    <div class="small" style="margin-bottom:8px;">展示 RAG/CPG/药典等可引用来源。</div>
    <div class="col" style="gap:8px;">
      <div v-for="(c,idx) in topCitations" :key="idx" class="card" style="padding:12px;">
        <div style="font-weight:500">{{ c.title }}</div>
        <div class="small" style="margin-top:6px;">{{ c.source }} · {{ c.loc }}</div>
      </div>
      <div v-if="topCitations.length===0" class="small">暂无引用</div>
    </div>
  </div>
</template>
<script setup>
import { computed } from 'vue'
import { storeToRefs } from 'pinia'
import { useMDTStore } from '../store'

const store = useMDTStore()
const { messages } = storeToRefs(store)

const topCitations = computed(()=>{
  const latest = [...messages.value].reverse().find(m => m.role==='agent' && m.citations?.length)
  if(!latest) return []
  return latest.citations.map((t, i) => {
    const [source, loc] = t.split(' ')
    return { title: `证据 ${i+1}`, source: source || t, loc: loc || '' }
  })
})
</script>
