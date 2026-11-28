#!/usr/bin/env bash
# Regenera todos los entregables derivados de LUMI & FRIENDS.
# Requisitos: python3 + openpyxl (mido y numpy para los WAV); node + playwright (con Chromium) para PNG y storyboards.
set -euo pipefail
cd "$(dirname "$0")/../.."
python3 lumi-friends/tools/build_docs.py
python3 lumi-friends/tools/build_pilots.py
node lumi-friends/tools/build-brand-assets.mjs
node lumi-friends/tools/build-storyboards.mjs
python3 lumi-friends/tools/build_dashboard_data.py
python3 lumi-friends/tools/build_finance.py
python3 lumi-friends/tools/make_midi.py
python3 lumi-friends/tools/render_midi_preview.py || echo "(WAV omitidos: instala mido y numpy)"
echo "Listo."
