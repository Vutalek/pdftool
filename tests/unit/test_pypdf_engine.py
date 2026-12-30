from pathlib import Path
from typing import List

import pytest
from pypdf import PdfReader

from pdftool.engines import PyPdfEngine

@pytest.fixture(scope="module")
def engine() -> PyPdfEngine:
    return PyPdfEngine()

def test_merge(pdfs: List[Path], engine: PyPdfEngine, tmp_path: Path):
    output = tmp_path / "merge.pdf"
    engine.merge(pdfs, output)

    assert output.exists()
    assert len(PdfReader(output).pages) == 3

def test_delete_page_new_file(pdfs: List[Path], engine: PyPdfEngine, tmp_path: Path):
    output = tmp_path / "new_file.pdf"
    engine.delete_page(pdfs[1], 2, output)

    assert output.exists()
    assert len(PdfReader(output).pages) == 1

def test_delete_page_modify(pdfs: List[Path], engine: PyPdfEngine):
    engine.delete_page(pdfs[1], 2, pdfs[1])

    assert len(PdfReader(pdfs[1]).pages) == 1

def test_split(pdfs: List[Path], engine: PyPdfEngine, tmp_path: Path):
    engine.split(pdfs[1], 2)

    assert (tmp_path / "f2_part1.pdf").exists()
    assert (tmp_path / "f2_part2.pdf").exists()
    assert len(PdfReader(tmp_path / "f2_part1.pdf").pages) == 1
    assert len(PdfReader(tmp_path / "f2_part2.pdf").pages) == 1