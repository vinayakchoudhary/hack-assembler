#!/usr/bin/env bash
set -euo pipefail


make_hack_and_test() {
    asm_file="$1"
    hack_file="${asm_file%.asm}".hack
    python3 assembler.py inputs/"$asm_file" outputs/"$hack_file"
    printf "checking %s\n" "$asm_file"
    diff outputs/"$hack_file" expected_outputs/"$hack_file"
    printf "end of difference for %s\n" "$asm_file"
}

mkdir -p outputs

if [[ $# -eq 0 ]]; then
    for path in inputs/*.asm; do
        file=$(basename "$path")
        make_hack_and_test "$file"
    done
else
    make_hack_and_test "$1"
fi

    
