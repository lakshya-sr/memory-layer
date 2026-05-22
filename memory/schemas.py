from dataclasses import dataclass


@dataclass
class Memory:
    id: int
    conversation_id: str
    role: str
    content: str
    timestamp: str
