
import uuid
from .base import Agent
from ..types import AgentMessage, Payload, Claim

class EvidenceAgent(Agent):
    name = "EvidenceAgent"
    def handle(self, msg: AgentMessage):
        out = AgentMessage(
            id=str(uuid.uuid4()),
            case_id=msg.case_id,
            round=msg.round,
            type="AGENT_OUTPUT",
            **{"from": self.name},
            to=["LeadPhysicianAgent"],
            payload=Payload(claims=[Claim(statement="EvidenceAgent processed", confidence=0.7)]),
            citations=[]
        )
        return [out]
