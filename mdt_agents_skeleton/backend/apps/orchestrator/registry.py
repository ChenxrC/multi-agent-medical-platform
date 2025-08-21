
from .bus import EventBus
from .agents.triage import TriageAgent
from .agents.lead import LeadPhysicianAgent
from .agents.radiology import RadiologyAgent
from .agents.oncology import OncologyAgent
from .agents.cardio import CardioAgent
from .agents.evidence import EvidenceAgent
from .agents.safety import SafetyAgent
from .agents.report import ReportAgent
from .agents.coding import CodingAgent
from .agents.kb import KBAgent
from .agents.history import HistoryAgent

BUS = EventBus()
AGENTS = {
    "TriageAgent": TriageAgent(BUS),
    "LeadPhysicianAgent": LeadPhysicianAgent(BUS),
    "RadiologyAgent": RadiologyAgent(BUS),
    "OncologyAgent": OncologyAgent(BUS),
    "CardioAgent": CardioAgent(BUS),
    "EvidenceAgent": EvidenceAgent(BUS),
    "SafetyEthicsAgent": SafetyAgent(BUS),
    "ReportWriterAgent": ReportAgent(BUS),
    "CodingBillingAgent": CodingAgent(BUS),
    "KBManagerAgent": KBAgent(BUS),
    "HistoryPoolAgent": HistoryAgent(BUS),
}

def get_agent(name: str):
    return AGENTS[name]
