#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="$DIR/cert_nu20_interval.c"
BUILD_DIR="$DIR/.build_c99"
rm -rf "$BUILD_DIR"
mkdir -p "$BUILD_DIR"
trap 'rm -rf "$BUILD_DIR"' EXIT

CFLAGS_COMMON="-std=c99 -Wall -Wextra -Werror -ffp-contract=off -mno-fma -fno-builtin"

gcc -O0 $CFLAGS_COMMON "$SRC" -o "$BUILD_DIR/cert_O0"
gcc -O2 $CFLAGS_COMMON "$SRC" -o "$BUILD_DIR/cert_O2"
gcc -O1 -g -fsanitize=undefined -fno-sanitize-recover=all -fno-omit-frame-pointer $CFLAGS_COMMON "$SRC" -o "$BUILD_DIR/cert_ubsan"

fma_o0=$(objdump -d "$BUILD_DIR/cert_O0" | grep -Eic '\bv?fn?m(add|sub)' || true)
fma_o2=$(objdump -d "$BUILD_DIR/cert_O2" | grep -Eic '\bv?fn?m(add|sub)' || true)
echo "FMA_O0=$fma_o0 FMA_O2=$fma_o2"
if [ "$fma_o0" -ne 0 ] || [ "$fma_o2" -ne 0 ]; then
    echo "FAIL: FMA instructions detected" >&2
    exit 1
fi
echo "FMA=0 verified via objdump -d"

"$BUILD_DIR/cert_O0" > "$BUILD_DIR/out_O0.txt"
"$BUILD_DIR/cert_O2" > "$BUILD_DIR/out_O2.txt"
"$BUILD_DIR/cert_ubsan" > "$BUILD_DIR/out_ubsan.txt"

h0=$(sha256sum "$BUILD_DIR/out_O0.txt" | awk '{print $1}')
h2=$(sha256sum "$BUILD_DIR/out_O2.txt" | awk '{print $1}')
hu=$(sha256sum "$BUILD_DIR/out_ubsan.txt" | awk '{print $1}')

echo "sha256 O0:    $h0"
echo "sha256 O2:    $h2"
echo "sha256 UBSan: $hu"

if [ "$h0" != "$h2" ] || [ "$h0" != "$hu" ]; then
    echo "FAIL: optimization or UBSan SHA-256 digests mismatch" >&2
    exit 1
fi
echo "-O0 == -O2 == UBSan byte-identical SHA-256 verified"

cat "$BUILD_DIR/out_O0.txt"

# Paired sabotage control checks (unsabotaged control passes; 4 sabotaged mutants fail)
if ! "$BUILD_DIR/cert_O2" --selftest; then
    echo "FAIL: unsabotaged control failed" >&2
    exit 1
fi
for m in 1 2 3 4; do
    if "$BUILD_DIR/cert_O2" --sabotage "$m" >/dev/null 2>&1; then
        echo "FAIL: sabotage mutant $m passed unexpectedly" >&2
        exit 1
    fi
done
echo "PASS: all 4 sabotage mutants rejected and unsabotaged control passed"
