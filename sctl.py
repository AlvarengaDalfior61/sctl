import re
import paramiko

class Node:
    def __init__(self, ipv4_adress: str, mac_adress: str, ssh_key_file_name: str):
        # validity checks
        ## IP CHECK
        if not re.match("^((25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9]?[0-9])\\.){3}(25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9]?[0-9])$", ipv4_adress):
            print("invalid ip")
            #raise Exception("INVALID IP ADDRESS")

        ## MAC CHECK
        if not re.match("[0-9a-f]{2}([-:]?)[0-9a-f]{2}(\\1[0-9a-f]{2}){4}$", mac_adress.lower()):
            print("invalid mac")
            #raise Exception("INVALID MAC ADDRESS")

        self.ip = ipv4_adress
        self.mac = mac_adress
        self.ssh_file = "ssh_files/" + ssh_default_settings

ssh_default_settings = ("admin", "")

def update(Node):
    ## TODO: sudo apt update ends with "Fetched"
    ## TODO: sudo apt upgrade ends with ""
    pass


