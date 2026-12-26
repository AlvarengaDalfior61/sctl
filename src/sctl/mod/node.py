import typer
from typing import Annotated

from sctl.data._state import state

# description='Manages multiple computers through secure shell, does updates, one server at a time, in a way that guarantees availability, built for debian servers.',
app = typer.Typer()

# Commands
@app.command("new")
def new(
    text: list[str] = typer.Argument(None),
    ):
    """adds a new node to the node list"""
    print("scientists have descovered hi....")