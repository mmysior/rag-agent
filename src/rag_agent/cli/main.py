import click

from rag_agent.cli.ner import extract
from rag_agent.cli.sentiment import classify


@click.group()
def main() -> None:
    """Extract entities or classify sentiment in a text file."""


main.add_command(extract)
main.add_command(classify)
