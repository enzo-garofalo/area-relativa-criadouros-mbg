#!/usr/bin/env bash
# Download only the CVAT XML annotations of MBG v1 flights into dados/brutos/videoNN.xml.
#
# Usage: bash baixar_xmls.sh [NN ...]      (default: all flights, 01..13)
#        DEST=other/dir bash baixar_xmls.sh 02 06
#
# Each flight-mbgNN.tgz holds flight-mbgNN/ann/videoNN.xml followed by the video (.avi).
# The XML comes first, so tar stops as soon as it is extracted ($PARAR) and the
# download is cut off without transferring the video. If a future archive puts the XML
# after the video, it still works, but the whole file is downloaded.
# The XML is written to stdout (-O), so nothing from the archive touches the filesystem
# except that single file.
set -uo pipefail

BASE=http://www02.smt.ufrj.br/~tvdigital/database/mosquito/data/001/tgz
DEST="${DEST:-$(dirname "$0")/dados/brutos}"
mkdir -p "$DEST"

# Stop reading the archive after the first match: --occurrence=1 in GNU tar (Linux, Git Bash),
# -q (--fast-read) in bsdtar (macOS). TAR may point to another tar binary.
TAR="${TAR:-tar}"
if "$TAR" --version 2>/dev/null | grep -q 'GNU tar'; then PARAR="--occurrence=1"; else PARAR="-q"; fi

# Without arguments: all flights. (No mapfile, so it also runs on bash 3.2, the macOS default.)
if [ $# -gt 0 ]; then voos=("$@"); else voos=(01 02 03 04 05 06 07 08 09 10 11 12 13); fi

falhas=()
for v in "${voos[@]}"; do
  if ! [[ "$v" =~ ^[0-9]+$ ]] || ((10#$v < 1 || 10#$v > 13)); then
    echo "video$v: numero invalido (use 01..13)" >&2; falhas+=("$v"); continue
  fi
  n=$(printf '%02d' "$((10#$v))")
  alvo="$DEST/video$n.xml"
  if [ -s "$alvo" ]; then echo "video$n.xml: ja existe, pulando"; continue; fi

  tmp=$(mktemp "$alvo.part.XXXX")
  curl -sSfL "$BASE/flight-mbg$n.tgz" 2>/dev/null \
    | "$TAR" -xzO $PARAR "flight-mbg$n/ann/video$n.xml" > "$tmp" 2>/dev/null

  # Validate the content itself instead of exit codes: curl/gzip are killed on purpose
  # when tar stops early, so their non-zero status is expected.
  if [ -s "$tmp" ] && tail -c 100 "$tmp" | grep -q '</annotations>'; then
    chmod 644 "$tmp"; mv "$tmp" "$alvo"; echo "video$n.xml: ok ($(wc -c < "$alvo") bytes)"
  else
    rm -f "$tmp"; echo "video$n.xml: FALHOU (download interrompido ou XML ausente no .tgz)" >&2; falhas+=("$n")
  fi
done

if [ ${#falhas[@]} -gt 0 ]; then echo "Falhas: ${falhas[*]}" >&2; exit 1; fi
echo "Pronto. Lembre de acrescentar a altitude de cada video novo em altitudes.csv."
