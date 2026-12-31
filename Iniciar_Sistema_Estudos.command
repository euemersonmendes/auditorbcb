#!/bin/zsh
cd "$(dirname "$0")"
echo "Iniciando Sistema de Estudos BCB 2026 em http://127.0.0.1:5050 ..."
(sleep 1 && open "http://127.0.0.1:5050") &
python3 web_app/app.py
