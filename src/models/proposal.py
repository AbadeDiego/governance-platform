from dataclasses import dataclass

@dataclass
class Proposal:
    id: str
    title: str
    trl: int
    investment: float
    regulatory: bool
    proposer: str
