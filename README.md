# pdftool

A command-line tool for merging PDFs, removing pages, and splitting documents.

## Install with [uv](https://docs.astral.sh/uv/)

```sh
uv tool install https://github.com/Vutalek/pdftool/archive/refs/heads/main.zip
```

## Commands

Page numbers start at 1.

| Command | Example | Result |
| --- | --- | --- |
| `merge` | `pdftool merge cover.pdf report.pdf -o book.pdf` | Combines the files in the order given. |
| `delete-page` | `pdftool delete-page book.pdf 2 -o edited.pdf` | Removes page 2. **Without `-o`, the original file is modified.** |
| `split` | `pdftool split book.pdf 3` | Saves pages 1–2 to `book_part1.pdf` and page 3 onward to `book_part2.pdf`. |

## Uninstall

```sh
uv tool uninstall pdftool
```
