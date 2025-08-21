
import uuid
from .base import Agent
from ..types import AgentMessage, Payload, Claim

SPECIALTY_MAP = {
    "chest pain": ["CardioAgent"],
    "mass": ["OncologyAgent","RadiologyAgent"],
}

class TriageAgent(Agent):
    name = "TriageAgent"
    produces = ["PLAN_ROUND"]

    def handle(self, msg: AgentMessage):
        text = " ".join([c.statement for c in msg.payload.claims]) if msg.payload and msg.payload.claims else ""
        targets = []
        for k, v in SPECIALTY_MAP.items():
            if k in text.lower():
                targets.extend(v)
        if not targets:
            targets = ["RadiologyAgent"]

        out = AgentMessage(
            id=str(uuid.uuid4()),
            case_id=msg.case_id,
            round=msg.round,
            type="AGENT_OUTPUT",
            **{"from": self.name},
            to=targets,
            payload=Payload(claims=[Claim(statement="triage: routed", confidence=0.9)]),
            citations=[]
        )
        return [out]
