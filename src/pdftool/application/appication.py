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
        try:
            op = self.ui.get_op()
            if op == "merge":
                paths, output = self.ui.read_merge_op()
                self.engine.merge(paths, output)
                self.ui.success_merge_op(paths, output)
            elif op == "delete-page":
                path, page, output = self.ui.read_delete_page_op()
                self.engine.delete_page(path, page, output)
                self.ui.success_delete_page_op(path, page, output)
            elif op == "split":
                    path, page = self.ui.read_split_op()
                    self.engine.split(path, page)
                    self.ui.success_split_op(path, page)
            else:
                self.ui.unknown_command_message()
        except Exception as e:
            self.ui.error_message(str(e))

    def run(self):
        try:
            self.init()
            while(not self.isend()):
                self.main()
        finally:
            self.close()