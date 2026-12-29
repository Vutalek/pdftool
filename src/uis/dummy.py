from typing import List, Tuple
from argparse import ArgumentParser

from ..ui.ui import UI
from ..types import OpType


class Dummy(UI):
    def __init__(self):
        super().__init__()

    def init(self) -> None:
        parser = ArgumentParser()
        parser.add_argument("--op")
        parser.add_argument("-o", "--output")
        parser.add_argument("--files", nargs="+")
        self.args = parser.parse_args()

        print("Hello, hacker!")

    def get_op(self) -> OpType:
        return self.args.op

    def read_merge_op(self) -> Tuple[List[str], str]:
        return self.args.files, self.args.output

    def success_merge_op(self, paths: List[str], output: str) -> None:
        print(f"Merged file saved in {output}.")

    def unknown_command_message(self) -> None:
        print(f"Unknown command")

    def close(self) -> None:
        print("Goodbye, hacker!")