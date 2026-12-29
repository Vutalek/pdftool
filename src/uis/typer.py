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
        self._merge_args: Optional[Tuple[List[str], str]] = None

        @self.app.callback()
        def main() -> None:
            """PDF file operations."""

        self.app.command("merge")(self._merge)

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
        self._merge_args = ([str(path) for path in files], str(output))

    def init(self) -> None:
        self._op = None
        self._merge_args = None
        try:
            self.app()
        except SystemExit as exc:
            if exc.code != 0 or self._op is None:
                raise

    def get_op(self) -> OpType:
        if self._op is None:
            raise RuntimeError("No operation has been selected. Call init() first.")
        return self._op

    def read_merge_op(self) -> Tuple[List[str], str]:
        if self._merge_args is None:
            raise RuntimeError("No merge operation has been selected.")
        return self._merge_args

    def success_merge_op(self, paths: List[str], output: str) -> None:
        typer.echo(f"Merged file saved in {output}.")

    def unknown_command_message(self) -> None:
        typer.echo("Unknown command", err=True)

    def close(self) -> None:
        pass
