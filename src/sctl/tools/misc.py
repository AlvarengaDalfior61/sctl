import os


# TOOLS
def confirm(prompt: str):
    confirm = input(prompt + '\nType \'YES\' to confirm or \'no\' to go back.\n? ')
    if confirm == 'YES':
        return True


def exists(path: str):
    return os.path.isfile(path)


def is_up(ip: str):
    return os.system('ping -c 1 {}'.format(ip)) == 0
