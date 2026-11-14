from pathlib import Path

import click
from rich.console import Console
from rich.table import Table

from rag_agent.services.ner import extract_entities


@click.command("extract")
@click.argument("file", type=click.Path(exists=True, dir_okay=False, readable=True, path_type=Path))
def extract(file: Path) -> None:
    """Extract people, organizations, and locations from FILE."""
    try:
        entities = extract_entities(file.read_text(encoding="utf-8"))
    except Exception as exc:
        raise click.ClickException(str(exc)) from exc

    table = Table(title="Named entities")
    table.add_column("Type")
    table.add_column("Entities")
    for label, values in entities.model_dump().items():
        table.add_row(label, ", ".join(values) or "—")
    Console().print(table)
