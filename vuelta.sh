#!/bin/bash
# LOWERS · una vuelta del motor desde el Mac, compartiendo estado con la nube.
#
# Baja el estado del repo, da la vuelta, y lo sube de vuelta. Asi el Mac y
# GitHub Actions nunca se contradicen: los dos leen y escriben el mismo estado.
# Esta es la red de seguridad; el que manda es GitHub.

export LANG=en_US.UTF-8
export LC_ALL=en_US.UTF-8
export PATH="/usr/local/bin:/usr/bin:/bin:$PATH"

cd "$HOME/Documents/LOW/discord" || exit 1

git pull --rebase --autostash -q 2>/dev/null

/usr/local/bin/python3 motor.py

git add -A estado.json clippers.json 2>/dev/null
if ! git diff --quiet --cached 2>/dev/null; then
    git commit -q -m "estado desde el Mac $(date -u '+%Y-%m-%d %H:%M') UTC"
    git pull --rebase --autostash -q 2>/dev/null
    git push -q 2>/dev/null || echo "   (no se pudo subir el estado, se intenta en la proxima)"
fi
