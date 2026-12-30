from pathlib import Path

import pytest

from pdftool.uis import TyperUI


@pytest.fixture(scope="module")
def typer_ui() -> TyperUI:
    return TyperUI()

def test_error_message(typer_ui: TyperUI, capsys):
    typer_ui.error_message("Test message.")

    err = capsys.readouterr()

    assert err.out == ""
    assert err.err == "Error: Test message.\n"

def test_merge_methods(typer_ui: TyperUI, capsys):
    typer_ui._merge([Path("f1.pdf"), Path("f2.pdf")], Path("f3.pdf"))

    op = typer_ui.get_op()
    paths, output = typer_ui.read_merge_op()
    typer_ui.success_merge_op(paths, output)
    captured = capsys.readouterr()

    assert op == "merge"
    assert paths == [Path("f1.pdf"), Path("f2.pdf")]
    assert output == Path("f3.pdf")
    assert captured.out == "Merged file saved in f3.pdf.\n"

@pytest.mark.parametrize(
        "output_path, expected_message",
        [
            ("f1.pdf", "File f1.pdf has been modified.\n"),
            ("f3.pdf", "Result has been saved in f3.pdf.\n")
        ]
)
def test_delete_page_methods(typer_ui: TyperUI, capsys, output_path, expected_message):
    typer_ui._delete_page(Path("f1.pdf"), 1, Path(output_path))

    op = typer_ui.get_op()
    path, page, output = typer_ui.read_delete_page_op()
    typer_ui.success_delete_page_op(path, page, output)
    captured = capsys.readouterr()

    assert op == "delete-page"
    assert path == Path("f1.pdf")
    assert output == Path(output_path)
    assert captured.out == expected_message

def test_split_methods(typer_ui: TyperUI, capsys):
    typer_ui._split(Path("f2.pdf"), 2)

    op = typer_ui.get_op()
    path, page = typer_ui.read_split_op()
    typer_ui.success_split_op(path, page)
    captured = capsys.readouterr()

    assert op == "split"
    assert path == Path("f2.pdf")
    assert page == 2
    assert captured.out == "Split files saved in f2_part1.pdf and f2_part2.pdf.\n"