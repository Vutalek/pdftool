from pathlib import Path
from typing import List

import pypdf

from ..pdfengine import PdfEngine


class PyPdfEngine(PdfEngine):
    def __init__(self):
        super().__init__()

    def merge(self, paths: List[Path], output: Path) -> None:
        writer = pypdf.PdfWriter()
        for path in paths:
            writer.append(path)
        writer.write(output)
        writer.close()
