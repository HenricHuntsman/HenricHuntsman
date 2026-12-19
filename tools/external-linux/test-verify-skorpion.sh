#!/usr/bin/env bash
# Offline regression checks. Only a temporary script copy uses the fixture digest.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
mkdir bin
export PATH="$PWD/bin:$PATH"
cat > bin/aria2c <<'EOF'
#!/usr/bin/env bash
set -eu
for arg in "$@"; do
    case "$arg" in --dir=*) dir=${arg#--dir=} ;; esac
done
printf fixture > "$dir/skorpion.iso"
case "$SCENARIO" in
    timeout) exit 124 ;;
    empty) : > "$dir/skorpion.iso" ;;
    incomplete) touch "$dir/skorpion.iso.aria2" ;;
esac
EOF
cat > bin/xorriso <<'EOF'
#!/usr/bin/env bash
touch inspected
if [[ $SCENARIO == bad_catalogue ]]; then exit 32; fi
EOF
chmod +x bin/*
digest=$(printf fixture | sha256sum)
sed "s/^expected=.*/expected=${digest%% *}/" "$here/verify-skorpion.sh" > fixture.sh
export SCENARIO
for SCENARIO in timeout empty incomplete mismatch bad_catalogue success existing; do
    mkdir "$SCENARIO"
    (
        cd "$SCENARIO"
        script=../fixture.sh
        if [[ $SCENARIO == mismatch ]]; then script="$here/verify-skorpion.sh"; fi
        if [[ $SCENARIO == existing ]]; then printf original > skorpion.iso; fi
        rc=0
        bash "$script" > log 2>&1 || rc=$?
        case "$SCENARIO" in
            timeout) [[ $rc == 124 && ! -e evidence/iso-sha256.txt ]] ;;
            bad_catalogue) [[ $rc == 32 && -e inspected ]] ;;
            success) [[ $rc == 0 && -e inspected && $(cat skorpion.iso) == fixture ]] ;;
            existing) [[ $rc != 0 && $(cat skorpion.iso) == original ]] ;;
            mismatch) [[ $rc != 0 ]] && grep -q FAILED evidence/iso-checksum-verification.txt || exit 1 ;;
            *) [[ $rc != 0 ]] ;;
        esac
        if [[ $SCENARIO != success && $SCENARIO != existing ]]; then
            [[ ! -e skorpion.iso ]]
        fi
        if [[ $SCENARIO != success && $SCENARIO != bad_catalogue ]]; then
            [[ ! -e inspected ]]
        fi
        echo "PASS $SCENARIO"
    )
done
