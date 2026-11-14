import click
import pydantic_ai

from rag_agent.cli.chat import chat
from rag_agent.cli.ner import extract
from rag_agent.cli.sentiment import classify


@click.group()
def main() -> None:
    """Extract entities, classify sentiment, or chat with your data."""
    pydantic_ai.BANNER_ENABLED = False


main.add_command(extract)
main.add_command(classify)
main.add_command(chat)
