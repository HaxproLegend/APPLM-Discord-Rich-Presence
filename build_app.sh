#!/bin/bash
set -euo pipefail

APP_NAME="Apple Music Discord RPC"
ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"
BUILD_DIR="$ROOT_DIR/build"
DIST_DIR="$ROOT_DIR/dist"

cd "$ROOT_DIR"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt pyinstaller

rm -rf "$BUILD_DIR" "$DIST_DIR"
pyinstaller --noconfirm --clean --windowed \
  --name "$APP_NAME" \
  --icon assets/apple-music.icns \
  --add-data "config.json:." \
  main.py

echo "Built: $DIST_DIR/$APP_NAME.app"
