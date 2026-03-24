"""
Command Line Interface for doc2md
"""

import click
import os
from pathlib import Path
from . import __version__
from .html2md import HTML2MD
from .word2md import Word2MD
from .excel2md import Excel2MD


SUPPORTED_EXTENSIONS = {
    ".html": "HTML",
    ".htm": "HTML",
    ".docx": "Word",
    ".xlsx": "Excel",
    ".xls": "Excel",
    ".xlsm": "Excel",
    ".csv": "CSV",
}


def detect_type(source: str) -> str:
    """Detect file type from extension"""
    ext = Path(source).suffix.lower()
    return SUPPORTED_EXTENSIONS.get(ext, "unknown")


@click.group()
@click.version_option(version=__version__)
def cli():
    """doc2md - Convert HTML, Word, Excel to Markdown"""
    pass


@cli.command()
@click.argument("input", type=click.Path(exists=True))
@click.option("-o", "--output", type=click.Path(), help="Output file/directory path")
@click.option("-t", "--type", "force_type", type=click.Choice(["html", "word", "excel", "auto"]),
              default="auto", help="Force input file type")
def convert(input, output, force_type):
    """Convert a file to Markdown"""
    input_path = Path(input)

    # Detect file type
    if force_type == "auto":
        file_type = detect_type(input)
    else:
        type_map = {"html": "HTML", "word": "Word", "excel": "Excel"}
        file_type = type_map.get(force_type, "unknown")

    if file_type == "unknown":
        click.echo(f"Error: Unknown file type for {input}", err=True)
        click.echo(f"Supported types: {', '.join(SUPPORTED_EXTENSIONS.values())}")
        return

    # Select converter
    if file_type == "HTML":
        converter = HTML2MD()
    elif file_type == "Word":
        converter = Word2MD()
    elif file_type == "Excel":
        converter = Excel2MD()
    else:
        click.echo(f"Error: Unsupported type {file_type}", err=True)
        return

    # Determine output path
    if output is None:
        if input_path.is_dir():
            output_path = None  # Will be printed to stdout
        else:
            output_path = input_path.with_suffix(".md")
    else:
        output_path = Path(output)

    # Convert
    try:
        if input_path.is_dir():
            # Batch convert
            count = 0
            output_path.mkdir(parents=True, exist_ok=True) if output_path else None

            for file in input_path.glob("*"):
                ext = file.suffix.lower()
                if ext in SUPPORTED_EXTENSIONS:
                    out_file = output_path / file.with_suffix(".md").name if output_path else None
                    converter.convert(str(file), str(out_file) if out_file else None)
                    count += 1

            click.echo(f"Converted {count} files")
        else:
            result = converter.convert(str(input_path), str(output_path) if output_path else None)
            if output_path:
                click.echo(f"Saved to {output_path}")
            else:
                click.echo(result)

    except Exception as e:
        click.echo(f"Error: {e}", err=True)


@cli.command()
def supported():
    """Show supported file formats"""
    click.echo("Supported file formats:")
    for ext, file_type in SUPPORTED_EXTENSIONS.items():
        click.echo(f"  {ext:8} - {file_type}")


if __name__ == "__main__":
    cli()
