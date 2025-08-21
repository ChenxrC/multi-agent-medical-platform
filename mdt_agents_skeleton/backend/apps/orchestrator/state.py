
import uuid
from .registry import get_agent
from .types import AgentMessage, Payload, Claim

def start_case(case_id: str):
    triage = get_agent("TriageAgent")
    seed = AgentMessage(
        id=str(uuid.uuid4()),
        case_id=case_id,
        round=1,
        type="AGENT_REQUEST",
        **{"from":"Orchestrator"},
        to=["TriageAgent"],
        payload=Payload(claims=[Claim(statement="mass in liver", confidence=0.6)]),
        citations=[]
    )
    msgs = triage.handle(seed)
    for m in msgs:
        triage.emit(m)
    return msgs
