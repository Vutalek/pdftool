from pathlib import Path
from typing import List

import pytest
from pypdf import PdfWriter


@pytest.fixture
def pdfs(tmp_path: Path) -> List[Path]:
    f1 = tmp_path / "f1.pdf"
    f2 = tmp_path / "f2.pdf"

    writer = PdfWriter()

    writer.add_blank_page(width=595, height=842)
    writer.write(f1)

    writer.add_blank_page(width=595, height=842)
    writer.write(f2)

    return [f1, f2]
