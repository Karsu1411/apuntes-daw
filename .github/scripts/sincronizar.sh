#!/usr/bin/env bash
# Sincroniza los apuntes del vault con este repo. No hace push.
# Uso: sincronizar.sh ORIGEN_AÑO2 REPO SHA_DEL_VAULT
#   ORIGEN_AÑO2  carpeta 02-Areas/DAW/Año-2 del checkout disperso del vault
#   REPO         checkout de apuntes-daw
#   SHA          último commit del vault que toca 02-Areas/DAW/Año-2
set -euo pipefail

origen=$1
repo=$2
sha=$3
scripts=$(cd "$(dirname "$0")" && pwd)
preparado=$(mktemp -d)
trap 'rm -rf "$preparado"' EXIT

python3 -I "$scripts/copiar_y_sanear.py" "$origen" "$preparado"

# --delete quita lo que ya no se publica; "P" protege lo propio del repo
rsync -a --delete \
  --filter='P /.git/' \
  --filter='P /.github/' \
  --filter='P /README.md' \
  --filter='P /.ultimo-sha' \
  --filter='P /docs/' \
  "$preparado/" "$repo/"

python3 -I "$scripts/indice.py" "$repo"
echo "$sha" > "$repo/.ultimo-sha"
python3 -I "$scripts/commits.py" "$repo"
