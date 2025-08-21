
<template>
  <div class="row" style="padding:16px; gap:16px;">
    <div style="width:280px;" class="col">
      <CasePanel class="card" />
      <AgentStatus class="card" style="flex:1;"/>
    </div>
    <div class="col" style="flex:1;">
      <div class="card" style="padding:16px;">
        <ChatBox />
      </div>
      <div class="row">
        <RoundSummary class="card" style="flex:1; padding:16px;"/>
        <CitationCard class="card" style="flex:1; padding:16px;"/>
      </div>
    </div>
  </div>
</template>
<script setup>
import ChatBox from '../components/ChatBox.vue'
import AgentStatus from '../components/AgentStatus.vue'
import RoundSummary from '../components/RoundSummary.vue'
import CitationCard from '../components/CitationCard.vue'
import CasePanel from '../components/CasePanel.vue'
</script>
