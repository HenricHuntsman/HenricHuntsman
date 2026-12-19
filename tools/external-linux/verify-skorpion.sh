#!/usr/bin/env bash
# Only publish the ISO to the boot step after a complete, verified transfer.
set -euo pipefail
mkdir -p evidence
if [[ -e skorpion.iso || -L skorpion.iso ]]; then
    echo "Refusing to overwrite an existing skorpion.iso" >&2
    exit 1
fi

stage=$(mktemp -d .skorpion-download.XXXXXXXX)
trap 'rm -rf "$stage"' EXIT
expected=cde94abb299ca213d38b69dfb1b9531903c9fe4ef3df9533ab2da566e2e03b64
url='https://downloads.sourceforge.net/project/skos/old_releases/skorpion_lite-3.5/skorpion_lite-3.5.iso'
if timeout 3600 aria2c --continue=true --max-connection-per-server=8 --split=8 \
    --min-split-size=16M --connect-timeout=15 --timeout=30 --max-tries=3 \
    --retry-wait=5 --summary-interval=30 --file-allocation=none \
    --dir="$stage" --out=skorpion.iso "$url" 2>&1 | tee evidence/download.log; then
    test -s "$stage/skorpion.iso"
    test ! -e "$stage/skorpion.iso.aria2"
else
    status=$?
    echo "ISO download failed (status $status). Verification and boot skipped." >&2
    exit "$status"
fi

(
    cd "$stage"
    sha256sum skorpion.iso > ../evidence/iso-sha256.txt
    printf '%s  skorpion.iso\n' "$expected" | sha256sum -c - 2>&1 |
        tee ../evidence/iso-checksum-verification.txt
)
file "$stage/skorpion.iso" > evidence/image-type.txt
xorriso -indev "$stage/skorpion.iso" -report_el_torito plain > evidence/boot-catalog.txt 2>&1
mv "$stage/skorpion.iso" skorpion.iso
