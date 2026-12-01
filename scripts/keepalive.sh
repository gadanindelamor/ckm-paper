#!/usr/bin/env bash
# keepalive.sh — actividad liviana cada N segundos, para correr en una terminal.
#
# Uso:  ./scripts/keepalive.sh [segundos]        (default 60)
#       Ctrl-C para cortar.
#
# Salvedad: GitHub mide la inactividad del codespace por interacción del
# usuario, no por procesos corriendo. Esto ayuda si lo que se corta es la
# conexión o la terminal; no garantiza evitar el timeout de la plataforma.
set -u
INTERVALO="${1:-60}"
cd "$(dirname "$0")/.."
echo "keepalive cada ${INTERVALO}s — $(pwd) — Ctrl-C para cortar"
while true; do
    printf '%s  %s  archivos:%s  git:%s\n' \
        "$(date '+%H:%M:%S')" \
        "$(uptime | sed 's/.*load average: //')" \
        "$(ls -1 | wc -l)" \
        "$(git rev-parse --short HEAD 2>/dev/null || echo '-')"
    sleep "$INTERVALO"
done
