#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""LOWERS · una vuelta del motor desde el Mac, compartiendo estado con la nube.

Baja el estado del repo, da la vuelta, y lo sube de vuelta. Asi el Mac y
GitHub Actions leen y escriben el mismo estado y nunca se contradicen.

Va en Python y no en bash porque launchd no tiene permiso de macOS para
ejecutar un .sh dentro de ~/Documents, pero si para correr python3.
"""
import os
import subprocess
import sys
from datetime import datetime, timezone

DIR = os.path.dirname(os.path.abspath(__file__))
GIT = "/usr/bin/git"


def git(*args, silencioso=True):
    try:
        r = subprocess.run([GIT, *args], cwd=DIR, capture_output=True, text=True, timeout=120)
        if r.returncode != 0 and not silencioso:
            print(f"   git {' '.join(args)}: {r.stderr.strip()[:120]}")
        return r
    except Exception as err:
        print(f"   git {' '.join(args)} fallo: {err}")
        return None


def main():
    git("pull", "--rebase", "--autostash", "-q")

    sys.path.insert(0, DIR)
    import motor
    motor.main()

    git("add", "-A", "estado.json", "clippers.json")
    if git("diff", "--quiet", "--cached").returncode != 0:
        sello = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
        git("commit", "-q", "-m", f"estado desde el Mac {sello} UTC")
        git("pull", "--rebase", "--autostash", "-q")
        git("push", "-q", silencioso=False)


if __name__ == "__main__":
    main()
