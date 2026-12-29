from abc import ABC, abstractmethod

from ..ui import UI
from ..pdfengine import PdfEngine


class Application(ABC):
    def __init__(self, ui: UI, engine: PdfEngine):
        self.ui = ui
        self.engine = engine

    @abstractmethod
    def init(self) -> None:
        pass

    @abstractmethod
    def isend(self) -> bool:
        pass

    @abstractmethod
    def close(self) -> None:
        pass

    def main(self):
        op = self.ui.get_op()
        if op == "merge":
            paths, output = self.ui.read_merge_op()
            self.engine.merge(paths, output)
            self.ui.success_merge_op(paths, output)
        else:
            self.ui.unknown_command_message()

    def run(self):
        try:
            self.init()
            while(not self.isend()):
                self.main()
        finally:
            self.close()