import sys

import pytest
from pypdf import PdfReader

from pdftool.cli import CLIApplication


@pytest.fixture
def cli_app() -> CLIApplication:
    return CLIApplication()

def test_merge(cli_app, pdfs, tmp_path, capsys, monkeypatch):
    output = tmp_path / "merged.pdf"

    monkeypatch.setattr(sys, "argv", [
        "pdftool",
        "merge",
        *[str(path) for path in pdfs],
        "-o",
        str(output)
    ])

    cli_app.run()

    captured = capsys.readouterr()

    assert captured.err == ""
    assert captured.out == f"Merged file saved in {output}.\n"
    assert output.exists()
    assert len(PdfReader(output).pages) == 3

def test_delete_page(cli_app, pdfs, tmp_path, capsys, monkeypatch):
    output = tmp_path / "f3.pdf"

    monkeypatch.setattr(sys, "argv", [
        "pdftool",
        "delete-page",
        str(pdfs[1]),
        "-o",
        str(output)
    ])

    cli_app.run()

    captured = capsys.readouterr()

    assert captured.err == ""
    assert captured.out == f"Result has been saved in {output}.\n"
    assert output.exists()
    assert len(PdfReader(output).pages) == 1

def test_split(cli_app, pdfs, tmp_path, capsys, monkeypatch):
    monkeypatch.setattr(sys, "argv", [
        "pdftool",
        "split",
        str(pdfs[1]),
        "2"
    ])

    cli_app.run()

    captured = capsys.readouterr()

    assert captured.err == ""
    assert captured.out == f"Split files saved in {tmp_path / 'f2_part1.pdf'} and {tmp_path / 'f2_part2.pdf'}.\n"
    assert (tmp_path / "f2_part1.pdf").exists()
    assert (tmp_path / "f2_part2.pdf").exists()
    assert len(PdfReader(tmp_path / "f2_part1.pdf").pages) == 1
    assert len(PdfReader(tmp_path / "f2_part2.pdf").pages) == 1