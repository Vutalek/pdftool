from os import fsync
from pathlib import Path
from shutil import copymode
from tempfile import NamedTemporaryFile
from typing import List, Optional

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

    def delete_page(self, path: Path, page: int, output: Path) -> None:
        output = output.resolve()
        temporary_path: Optional[Path] = None
        try:
            with pypdf.PdfReader(path) as reader:
                page_count = len(reader.pages)
                if not 1 <= page <= page_count:
                    raise ValueError(f"Page must be between 1 and {page_count}.")

                writer = pypdf.PdfWriter(clone_from=reader)
                writer.remove_page(page - 1, clean=True)
                with NamedTemporaryFile(
                    mode="w+b",
                    dir=output.parent,
                    prefix=f".{output.name}.",
                    suffix=".tmp",
                    delete=False,
                ) as temporary_file:
                    temporary_path = Path(temporary_file.name)
                    writer.write(temporary_file)
                    temporary_file.flush()
                    fsync(temporary_file.fileno())
                writer.close()

            if output.exists():
                copymode(output, temporary_path)
            temporary_path.replace(output)
        finally:
            if temporary_path is not None:
                temporary_path.unlink(missing_ok=True)
