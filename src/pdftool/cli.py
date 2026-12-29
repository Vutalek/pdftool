from .application import Application
from .engines import PyPdfEngine
from .uis import TyperUI


class CLIApplication(Application):
    def __init__(self):
        super().__init__(TyperUI(), PyPdfEngine())
        self._switch = False

    def init(self) -> None:
        self.ui.init()

    def isend(self) -> bool:
        if self._switch:
            return True
        else:
            self._switch = True
            return False

    def close(self) -> None:
        self.ui.close()

def main() -> None:
    app = CLIApplication()
    app.run()