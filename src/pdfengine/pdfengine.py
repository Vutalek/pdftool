from abc import ABC, abstractmethod
from typing import List


class PdfEngine(ABC):
    def __init__(self):
        pass

    @abstractmethod
    def merge(self, paths: List[str], output: str) -> None:
        pass