from pathlib import Path

import pytest

from src.application import Application
from src.ui import UI
from src.pdfengine import PdfEngine


class DummyApplication(Application):
    def init(self):
        pass

    def isend(self):
        return True

    def close(self):
        pass

@pytest.fixture
def mocked_ui(mocker) -> UI:
    ui = mocker.create_autospec(UI, instance=True)
    return ui

@pytest.fixture
def mocked_engine(mocker) -> PdfEngine:
    engine = mocker.create_autospec(PdfEngine, instance=True)
    return engine

@pytest.fixture
def application(mocked_ui, mocked_engine) -> Application:
    return DummyApplication(mocked_ui, mocked_engine)

def test_run(mocker, mocked_ui, mocked_engine, application):
    paths = [Path("f1.pdf"), Path("f2.pdf")]
    output = Path("merged.pdf")

    mocked_ui.get_op.return_value = "merge"
    mocked_ui.read_merge_op.return_value = (paths, output)

    mocker.patch.object(
        application,
        "isend",
        side_effect=[False, True],
    )

    application.run()

    mocked_engine.merge.assert_called_once_with(paths, output)
    mocked_ui.read_merge_op.assert_called()    
    mocked_ui.error_message.assert_not_called()
    mocked_ui.success_merge_op.assert_called_once_with(paths, output)
