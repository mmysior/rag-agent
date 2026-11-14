from pathlib import Path

import click
from rich.console import Console
from rich.table import Table

from rag_agent.services.sentiment import classify_sentiment


@click.command("classify")
@click.argument("file", type=click.Path(exists=True, dir_okay=False, readable=True, path_type=Path))
def classify(file: Path) -> None:
    """Classify the overall sentiment of FILE."""
    try:
        result = classify_sentiment(file.read_text(encoding="utf-8"))
    except Exception as exc:
        raise click.ClickException(str(exc)) from exc

    table = Table(title="Sentiment")
    table.add_column("Sentiment")
    table.add_column("Reason")
    table.add_row(result.sentiment, result.reason)
    Console().print(table)
