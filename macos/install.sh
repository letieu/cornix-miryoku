#!/usr/bin/env bash
# Install the MacBook's home-row-mod rule into Karabiner-Elements (built-in
# keyboard only; the Cornix needs none of this).
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
dest="$HOME/.config/karabiner/assets/complex_modifications"
mkdir -p "$dest"
cp "$here/home-row-mods.json" "$dest/home-row-mods.json"
echo "installed: $dest/home-row-mods.json"
echo "Karabiner-Elements -> Complex Modifications -> Add rule -> 'Cornix home row mods' -> Enable"
