from abc import ABC, abstractmethod
from pathlib import Path
from typing import List


class PdfEngine(ABC):
    def __init__(self):
        pass

    @abstractmethod
    def merge(self, paths: List[Path], output: Path) -> None:
        pass

    @abstractmethod
    def delete_page(self, path: Path, page: int, output: Path) -> None:
        pass

    @abstractmethod
    def split(self, path: Path, page: int) -> None:
        pass