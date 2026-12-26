import re
import paramiko
import typer
from ruamel.yaml import yaml
from typing import Annotated

from sctl.data._state import state
from sctl.mod import node, utils

class Node:
    def __init__(self, ipv4_adress: str, mac_adress: str, ssh_key_file_name: str, enabled: bool = True, id: str = None):
        # validity checks
        ## IP CHECK
        if not re.match("^((25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9]?[0-9])\\.){3}(25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9]?[0-9])$", ipv4_adress):
            raise Exception("INVALID IP ADDRESS")

        ## MAC CHECK
        if not re.match("[0-9a-f]{2}([-:]?)[0-9a-f]{2}(\\1[0-9a-f]{2}){4}$", mac_adress.lower()):
            raise Exception("INVALID MAC ADDRESS")

        self.ip = ipv4_adressCallback
        self.mac = mac_adress
        self.ssh_file = "ssh_files/" + ssh_default_settings
        self.enabled = enabled
        self.id = id if id is not None else ipv4_adress.split('.')[3]

    def update(self):
        pass
        
ssh_default_settings = ("admin", "")

app = typer.Typer(
    context_settings={
       "help_option_names": ["-h", "--help"]
    }
)

# Import modules
app.add_typer(utils.app)
app.add_typer(node.app, name='node', help='node management')


# Callback
@app.callback()
def callback(
    verbose: Annotated[bool, typer.Option("-v", "--verbose", help="Verbose output")] = False,
    ):
    """Server Control."""
    state["verbose"] = verbose


def main() -> None:
    
    app()