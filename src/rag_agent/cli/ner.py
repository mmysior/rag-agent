from pathlib import Path

import click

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

    click.echo(entities.model_dump_json(indent=4))
