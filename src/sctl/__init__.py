import re
import paramiko
import typer
import yaml
from typing import Annotated


class Node:
    def __init__(self, ipv4_adress: str, mac_adress: str, ssh_key_file_name: str):
        # validity checks
        ## IP CHECK
        if not re.match("^((25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9]?[0-9])\\.){3}(25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9]?[0-9])$", ipv4_adress):
            raise Exception("INVALID IP ADDRESS")

        ## MAC CHECK
        if not re.match("[0-9a-f]{2}([-:]?)[0-9a-f]{2}(\\1[0-9a-f]{2}){4}$", mac_adress.lower()):
            raise Exception("INVALID MAC ADDRESS")

        self.ip = ipv4_adress
        self.mac = mac_adress
        self.ssh_file = "ssh_files/" + ssh_default_settings

    def update(self):
        pass
        
ssh_default_settings = ("admin", "")

app = typer.Typer(
    context_settings={
       "help_option_names": ["-h", "--help"]
    }
)

# description='Manages multiple computers through secure shell, does updates, one server at a time, in a way that guarantees availability, built for debian servers.',
# Commands
@app.callback()
def callback(
    verbose: Annotated[bool, typer.Option("-v", "--verbose", help="Verbose output")] = False,
    ):
    """Server Control."""
    state["verbose"] = verbose

@app.command("echo")
def echo(
    text: list[str] = typer.Argument(None),
    period: Annotated[bool, typer.Option("-p", "--period", help="Adds a period to the sentence")] = False
    ):
    """Echos your input"""
    output = " ".join(text or [])
    if state["dere"]:
        output = "umgh,,, " + output + "... baka..."
        if state["verbose"]:
            print("__I'm not a dere... baka...__")
    print(output + ('.' if (period and not output.endswith((".", "!", "?"))) else ''))

@app.command("node")
def node():
    pass

def main() -> None:
    app()