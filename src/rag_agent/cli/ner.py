from pathlib import Path

import click
from rich.console import Console
from rich.table import Table

from rag_agent.services.ner import extract_entities


@click.command("extract")
@click.argument("text", required=False)
@click.option(
    "--path",
    type=click.Path(exists=True, dir_okay=False, readable=True, path_type=Path),
    help="Read input text from a UTF-8 file instead of TEXT.",
)
def extract(text: str | None, path: Path | None) -> None:
    """Extract people, organizations, and locations from TEXT or --path."""
    if (text is None) == (path is None):
        raise click.UsageError("Provide either TEXT or --path, but not both.")
    try:
        if path is not None:
            text = path.read_text(encoding="utf-8")
        assert text is not None
        entities = extract_entities(text)
    except Exception as exc:
        raise click.ClickException(str(exc)) from exc

    table = Table(title="Named entities")
    table.add_column("Type")
    table.add_column("Entities")
    for label, values in entities.model_dump().items():
        table.add_row(label, ", ".join(values) or "—")
    Console().print(table)
