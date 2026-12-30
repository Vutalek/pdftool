from pathlib import Path
from typing import Annotated, List, Optional, Tuple

import typer

from ..types import OpType
from ..ui import UI


class TyperUI(UI):
    def __init__(self):
        super().__init__()
        self.app = typer.Typer(no_args_is_help=True)
        self._op: Optional[OpType] = None
        self._merge_args: Optional[Tuple[List[Path], Path]] = None
        self._delete_page_args: Optional[Tuple[Path, int, Optional[Path]]] = None
        self._split_args: Optional[Tuple[Path, int]] = None

        @self.app.callback()
        def main() -> None:
            """PDF file operations."""

        self.app.command("merge")(self._merge)
        self.app.command("delete-page")(self._delete_page)
        self.app.command("split")(self._split)

    def _merge(
        self,
        files: Annotated[
            List[Path],
            typer.Argument(exists=True, dir_okay=False, readable=True),
        ],
        output: Annotated[
            Path, typer.Option("--output", "-o", dir_okay=False, writable=True)
        ],
    ) -> None:
        """Merge PDF files in the given order."""
        self._op = "merge"
        self._merge_args = (files, output)

    def _delete_page(
        self,
        path: Annotated[
            Path,
            typer.Argument(exists=True, dir_okay=False, readable=True),
        ],
        page: Annotated[
            int, typer.Argument(min=1)
        ] = 1,
        output: Annotated[
            Optional[Path], typer.Option("--output", "-o", dir_okay=False, writable=True)
        ] = None,
    ) -> None:
        """Delete given page from file. If output is specified result will be saved there, otherwise it will modify given file."""
        self._op = "delete-page"
        self._delete_page_args = (path, page, output)

    def _split(
        self,
        path: Annotated[
            Path,
            typer.Argument(exists=True, dir_okay=False, readable=True),
        ],
        page: Annotated[
            int, typer.Argument(min=1)
        ] = 1,
    ) -> None:
        """Split file into two by page: first part will contain pages from 1 to (page - 1), second will contain pages from page to end."""
        self._op = "split"
        self._split_args = (path, page)

    def init(self) -> None:
        self._op = None
        self._merge_args = None
        self._delete_page_args = None
        try:
            self.app()
        except SystemExit as exc:
            if exc.code != 0 or self._op is None:
                raise

    def get_op(self) -> OpType:
        if self._op is None:
            raise RuntimeError("No operation has been selected. Call init() first.")
        return self._op

    def read_merge_op(self) -> Tuple[List[Path], Path]:
        if self._merge_args is None:
            raise RuntimeError("No merge operation has been selected.")
        return self._merge_args

    def success_merge_op(self, paths: List[Path], output: Path) -> None:
        typer.echo(f"Merged file saved in {output}.")

    def read_delete_page_op(self) -> Tuple[Path, int, Optional[Path]]:
        if self._delete_page_args is None:
            raise RuntimeError("No delete page operation has been selected.")
        path, page, output = self._delete_page_args
        return path, page, output if output is not None else path

    def success_delete_page_op(self, path: Path, page: int, output: Path) -> None:
        if path == output:
            typer.echo(f"File {path} has been modified.")
        else:
            typer.echo(f"Result has been saved in {output}.")

    def read_split_op(self) -> Tuple[Path, int]:
        if self._split_args is None:
            raise RuntimeError("No split operation has been selected.")
        path, page = self._split_args
        return path, page

    def success_split_op(self, path: Path, page: int) -> None:
        parent_folder = path.parent
        name = path.stem
        typer.echo(f"Split files saved in {parent_folder / f'{name}_part1.pdf'} and {parent_folder / f'{name}_part2.pdf'}.")

    def unknown_command_message(self) -> None:
        typer.echo("Unknown command", err=True)

    def error_message(self, message) -> None:
        typer.secho(
            f"Error: {message}",
            fg=typer.colors.RED,
            err=True,
        )

    def close(self) -> None:
        pass
