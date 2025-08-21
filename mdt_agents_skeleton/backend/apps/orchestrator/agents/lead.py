
import uuid
from .base import Agent
from ..types import AgentMessage, Payload, Claim

class LeadPhysicianAgent(Agent):
    name = "LeadPhysicianAgent"
    consumes = ["RadiologyAgent","OncologyAgent","CardioAgent"]

    def handle(self, msg: AgentMessage):
        # Demo: treat incoming as already consistent; emit summary
        summary = "一致: 专科意见无冲突；下一步：生成报告"
        out = AgentMessage(
            id=str(uuid.uuid4()),
            case_id=msg.case_id,
            round=msg.round,
            type="AGENT_OUTPUT",
            **{"from": self.name},
            to=["SafetyEthicsAgent"],
            payload=Payload(claims=[Claim(statement=summary, confidence=0.8)]),
            citations=[]
        )
        return [out]
