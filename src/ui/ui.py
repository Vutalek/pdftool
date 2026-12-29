from abc import ABC, abstractmethod
from typing import List, Tuple

from ..types import OpType


class UI(ABC):
    def __init__(self):
        pass

    @abstractmethod
    def init(self) -> None:
        pass

    @abstractmethod
    def get_op(self) -> OpType:
        pass

    @abstractmethod
    def read_merge_op(self) -> Tuple[List[str], str]:
        pass

    @abstractmethod
    def success_merge_op(self, paths: List[str], output: str) -> None:
        pass

    @abstractmethod
    def unknown_command_message(self) -> None:
        pass

    @abstractmethod
    def close(self) -> None:
        pass