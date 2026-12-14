from tempfile import TemporaryDirectory
from pathlib import Path
import os
import platform
import subprocess
import time

current_tempdir: TemporaryDirectory | None = None   # Keep most recent folder from being garbagecollected / closed

def create_tempdir() -> Path:
    global current_tempdir
    direct = TemporaryDirectory()
    current_tempdir = direct

    return Path(direct.name)

def open_folder(path):
    try:
        os.startfile(path)
    except AttributeError:
        subprocess.Popen(['xdg-open', path])

if __name__ == '__main__':
    open_folder(create_tempdir())
    time.sleep(5)

