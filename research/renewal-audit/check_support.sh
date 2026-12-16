#!/usr/bin/env bash
# Run from a clone with the #188 commit available. No writes in the checkout.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
model=b43ecbf49ed855dfb8f369bd4977b8039a1d68d6
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for name in lean-toolchain EbEModel.lean Audit.lean; do
    git -C "$here" show "$model:formalization/ebe-model/$name" > "$work/$name"
done
cp "$here/Support.lean" "$work/"
cd "$work"
lean --version | grep -F 'version 4.33.0,'
export LEAN_PATH="$work"
lean -DwarningAsError=true -o EbEModel.olean EbEModel.lean
audit() {
    lean -DwarningAsError=true "$1" | tee "$1.log"
    test "$(grep -c 'axioms' "$1.log")" -eq "$2"
    if grep -Fq 'sorryAx' "$1.log"; then
        echo "Unproved dependency in $1" >&2
        exit 1
    fi
}
audit Audit.lean 26
audit Support.lean 24
