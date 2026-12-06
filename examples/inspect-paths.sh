#!/bin/sh
set -eu

if [ "$#" -eq 0 ]; then
    printf 'Usage: %s PATH [PATH ...]\n' "$0" >&2
    exit 2
fi

for path do
    findmnt --target "$path"
    stat -c 'Device: %d | Inode: %i | Links: %h | Size: %s | %n' -- "$path"
done
