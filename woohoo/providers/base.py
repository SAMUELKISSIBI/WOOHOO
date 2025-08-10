from abc import ABC, abstractmethod
from typing import Dict
from ..result import Hit

class Provider(ABC):
    name: str

    def __init__(self, session, timeout: int = 20):
        self.session = session
        self.timeout = timeout

    @abstractmethod
    async def check(self, email: str) -> Hit:
        ...

def normalize_headers(extra: Dict[str, str] | None = None) -> Dict[str, str]:
    base = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome Safari",
        "Accept": "text/html,application/json;q=0.9,*/*;q=0.8"
    }
    if extra:
        base.update(extra)
    return base