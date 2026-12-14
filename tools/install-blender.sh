#!/usr/bin/env bash
# Descarga Blender oficial 4.2.3 LTS (pin) a ~/.cache/freecode-deps/ si falta.
# Fuera del proyecto a proposito: el tarball+extraido pesan ~1.2GB y exceden el limite de guardado.
set -euo pipefail
DEST="$HOME/.cache/freecode-deps/blender-4.2.3-linux-x64"
if [ -x "$DEST/blender" ]; then echo "Blender ya esta en $DEST"; exit 0; fi
mkdir -p "$HOME/.cache/freecode-deps"
TMP="$(mktemp -d)"
curl -fL -o "$TMP/blender.tar.xz" https://download.blender.org/release/Blender4.2/blender-4.2.3-linux-x64.tar.xz
tar xf "$TMP/blender.tar.xz" -C "$HOME/.cache/freecode-deps"
rm -rf "$TMP"
mkdir -p "$HOME/.local/bin"
ln -sf "$DEST/blender" "$HOME/.local/bin/blender"
"$DEST/blender" --version | head -1
