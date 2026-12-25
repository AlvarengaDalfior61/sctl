import typer
from typing import Annotated

from _state import state

# description='Manages multiple computers through secure shell, does updates, one server at a time, in a way that guarantees availability, built for debian servers.',
app = typer.Typer()

# Commands
@app.command("echo")
def echo(
    text: list[str] = typer.Argument(None),
    period: Annotated[bool, typer.Option("-p", "--period", help="Adds a period to the sentence")] = False
    ):
    """Echos your input"""
    output = " ".join(text or [])
    print(output + ('.' if (period and not output.endswith((".", "!", "?"))) else ''))
