
from pydantic import BaseModel, Field
from typing import List, Optional, Literal, Any

class Citation(BaseModel):
    id: str
    source: str
    loc: str

class Action(BaseModel):
    ask: str

class Claim(BaseModel):
    statement: str
    evidence_ids: List[str] = []
    confidence: float = 0.5

class Payload(BaseModel):
    claims: List[Claim] = []
    uncertainties: List[str] = []
    actions: List[Action] = []

class AgentMessage(BaseModel):
    id: str
    case_id: str
    round: int
    type: Literal["AGENT_OUTPUT","AGENT_REQUEST","SYSTEM"]
    schema: str = "mdt.v1"
    _from: str = Field(alias="from")
    to: List[str]
    payload: Payload
    citations: List[Citation] = []
    attachments: List[dict] = []
