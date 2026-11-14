from pathlib import Path

import click
from rich.console import Console
from rich.table import Table

from rag_agent.services.sentiment import classify_sentiment


@click.command("classify")
@click.argument("text", required=False)
@click.option(
    "--path",
    type=click.Path(exists=True, dir_okay=False, readable=True, path_type=Path),
    help="Read input text from a UTF-8 file instead of TEXT.",
)
def classify(text: str | None, path: Path | None) -> None:
    """Classify the overall sentiment of TEXT or --path."""
    if (text is None) == (path is None):
        raise click.UsageError("Provide either TEXT or --path, but not both.")
    try:
        if path is not None:
            text = path.read_text(encoding="utf-8")
        assert text is not None
        result = classify_sentiment(text)
    except Exception as exc:
        raise click.ClickException(str(exc)) from exc

    table = Table(title="Sentiment")
    table.add_column("Sentiment")
    table.add_column("Reason")
    table.add_row(result.sentiment, result.reason)
    Console().print(table)
