
import { BACKEND_WS } from './config'
import { useMDTStore } from '../store'

let sock = null

export function connect(caseId){
  const store = useMDTStore()
  const url = `${BACKEND_WS}/ws/case/${encodeURIComponent(caseId)}/`
  sock = new WebSocket(url)
  sock.onopen = () => store.setConnected(true)
  sock.onclose = () => store.setConnected(false)
  sock.onerror = () => store.setConnected(false)
  sock.onmessage = (ev) => {
    try{
      const msg = JSON.parse(ev.data)
      const name = msg.from || msg._from || 'Agent'
      const claims = msg.payload?.claims || []
      const content = claims.map(c => `• ${c.statement} (置信度 ${Math.round((c.confidence??0.5)*100)}%)`).join('\n')
      const citations = (msg.citations || []).map(c => `${c.source} ${c.loc}`)

      const store = useMDTStore()
      store.setAgentStatus(name, 'active')
      store.addMessage({ role:'agent', name, content, citations })
      setTimeout(()=>store.setAgentStatus(name, 'idle'), 1200)
    }catch(e){ console.error('WS parse error', e) }
  }
}
export function disconnect(){ if(sock){ sock.close(); sock=null } }
