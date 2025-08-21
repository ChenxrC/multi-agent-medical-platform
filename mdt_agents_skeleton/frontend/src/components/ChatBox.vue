
<template>
  <div class="col" style="gap:12px; height:520px;">
    <div style="display:flex; align-items:center; justify-content:space-between;">
      <div style="font-weight:600;">会诊对话</div>
      <div class="small">用户 ↔ LLM/Agents</div>
    </div>
    <div class="card scrolly" style="flex:1; padding:16px;">
      <div v-for="(m, i) in messages" :key="i" style="margin-bottom:12px;">
        <div class="small" style="margin-bottom:6px; opacity:.8;">
          <b>{{ m.role === 'user' ? '你' : (m.name || 'Agent') }}</b>
        </div>
        <div :class="['message', m.role==='user' ? 'user' : 'agent']">
          <div style="white-space:pre-wrap">{{ m.content }}</div>
          <div v-if="m.citations?.length" class="small" style="margin-top:8px;">
            引用：<span v-for="(c,idx) in m.citations" :key="idx">{{ c }}<span v-if="idx<m.citations.length-1">，</span></span>
          </div>
        </div>
      </div>
    </div>
    <div class="row">
      <input class="input" v-model="text" @keydown.enter.exact.prevent="send" placeholder="对 LLM/Agents 说点什么…" />
      <button class="button" @click="send">发送</button>
    </div>
  </div>
</template>
<script setup>
import { ref } from 'vue'
import { storeToRefs } from 'pinia'
import { useMDTStore } from '../store'
import { sendUserMessage } from '../services/api'

const store = useMDTStore()
const { messages, caseId } = storeToRefs(store)
const text = ref('')

async function send(){
  if(!text.value.trim()) return
  store.addMessage({ role:'user', name:'you', content: text.value })
  try{ await sendUserMessage(caseId.value, text.value) }catch(e){ /* demo: not implemented backend */ }
  text.value=''
}
</script>
