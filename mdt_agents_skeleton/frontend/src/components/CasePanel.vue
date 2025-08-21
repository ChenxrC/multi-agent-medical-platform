
<template>
  <div style="padding:16px;">
    <div style="font-weight:600; margin-bottom:8px;">病例面板</div>
    <div class="small" style="margin-bottom:8px;">设置 Case ID，连接后端 WebSocket，触发会诊。</div>
    <div class="col" style="gap:10px;">
      <input class="input" v-model="cid" placeholder="case-1" />
      <div class="row" style="gap:10px;">
        <button class="button" @click="start">开始演示</button>
        <button class="button" style="background:rgba(255,255,255,0.1)" @click="stop">断开</button>
      </div>
      <div class="divider"></div>
      <div class="small">轮次：<b>{{ round }}</b></div>
    </div>
  </div>
</template>
<script setup>
import { ref, watch } from 'vue'
import { useMDTStore } from '../store'
import { connect, disconnect } from '../services/ws'
const store = useMDTStore()

const cid = ref(store.caseId)
const round = ref(store.round)
watch(cid, v => store.setCase(v))

function start(){
  connect(store.caseId)
}
function stop(){ disconnect() }
</script>
