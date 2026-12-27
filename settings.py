import json
import os
import sys
import winreg
from dataclasses import asdict
from pathlib import Path
from subprocess import list2cmdline

import win32crypt

ROOT = Path(os.environ['LOCALAPPDATA']) / 'DSBridgeTG'
RUN = r'Software\Microsoft\Windows\CurrentVersion\Run'


def save(cfg, auto, root=ROOT):
    root.mkdir(exist_ok=True, parents=True)
    raw = json.dumps([asdict(cfg), auto]).encode()
    encrypted = win32crypt.CryptProtectData(raw, 'DSBridgeTG', None, None, None, 1)
    temp = root / 'settings.tmp'
    temp.write_bytes(encrypted)
    temp.replace(root / 'settings.bin')


def load(root=ROOT):
    path = root / 'settings.bin'
    if not path.exists():
        return {}, False
    data = win32crypt.CryptUnprotectData(path.read_bytes(), None, None, None, 1)[1]
    return json.loads(data)


def startup(enabled):
    command = [sys.executable]
    if not getattr(sys, 'frozen', False):
        command.append(str(Path(__file__).with_name('app.py')))
    with winreg.CreateKey(winreg.HKEY_CURRENT_USER, RUN) as key:
        if enabled:
            winreg.SetValueEx(key, 'DSBridgeTG', 0, winreg.REG_SZ,
                              list2cmdline(command + ['--startup']))
        else:
            try:
                winreg.DeleteValue(key, 'DSBridgeTG')
            except FileNotFoundError:
                pass

