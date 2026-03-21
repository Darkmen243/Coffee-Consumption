from abc import ABC, abstractmethod
from typing import List, Dict, Any


class BaseReport(ABC):
    def __init__(self, data: list[dict]):
        self.data = data

    @abstractmethod
    def build(self) -> List[Dict[str, Any]]:
        pass

    @abstractmethod
    def print(self, data: List[Dict[str, Any]]) -> None:
        pass