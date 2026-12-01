#!/bin/sh
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
bin=$(mktemp "${TMPDIR:-/tmp}/pup-adc.XXXXXX")
trap 'rm -f "$bin"' EXIT HUP INT TERM
set --
if [ "$(uname -s)" = Darwin ]; then
 set -- -isysroot "${SDKROOT:-/Library/Developer/CommandLineTools/SDKs/MacOSX.sdk}"
fi
"${CC:-cc}" "$@" -std=c99 -Wall -Wextra -Werror -pedantic -fsanitize=address,undefined -g \
 -I"$root/source" "$root/source/adc_diagnostic.c" "$root/tests/test_adc_diagnostic.c" -o "$bin"
"$bin"
