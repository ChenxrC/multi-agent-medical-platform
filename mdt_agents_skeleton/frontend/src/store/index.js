
import { defineStore } from 'pinia'

export const useMDTStore = defineStore('mdt', {
  state: () => ({
    caseId: 'case-1',
    connected: false,
    messages: [],
    agents: {
      TriageAgent: { status: 'idle' },
      RadiologyAgent: { status: 'idle' },
      OncologyAgent: { status: 'idle' },
      CardioAgent: { status: 'idle' },
      LeadPhysicianAgent: { status: 'idle' },
      SafetyEthicsAgent: { status: 'idle' },
      ReportWriterAgent: { status: 'idle' }
    },
    round: 1
  }),
  actions: {
    setCase(id){ this.caseId = id },
    setConnected(v){ this.connected = v },
    addMessage(msg){ this.messages.push(msg) },
    setAgentStatus(name, status){ if(this.agents[name]) this.agents[name].status = status },
    nextRound(){ this.round += 1 },
    resetChat(){ this.messages = [] }
  }
})
