from dataclasses import dataclass
from typing import Optional, Dict

@dataclass
class Hit:
    service: str
    exists: bool
    evidence: Optional[str] = None
    metadata: Optional[Dict] = None