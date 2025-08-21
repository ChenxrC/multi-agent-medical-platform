
from abc import ABC, abstractmethod
from ..types import AgentMessage, ValidationError

class Agent(ABC):
    name: str = "Agent"
    consumes: list[str] = []
    produces: list[str] = []

    def __init__(self, bus, stores=None, tools=None):
        self.bus, self.stores, self.tools = bus, stores or {}, tools or {}

    def emit(self, msg: AgentMessage):
        try:
            payload = msg.model_dump(by_alias=True)
        except ValidationError as e:
            raise e
        self.bus.publish(payload)

    @abstractmethod
    def handle(self, msg: AgentMessage) -> list[AgentMessage]: ...
