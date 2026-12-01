#!/bin/sh
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
bin=$(mktemp "${TMPDIR:-/tmp}/pup-power.XXXXXX")
trap 'rm -f "$bin"' EXIT HUP INT TERM
set --
if [ "$(uname -s)" = Darwin ]; then
 set -- -isysroot "${SDKROOT:-/Library/Developer/CommandLineTools/SDKs/MacOSX.sdk}"
fi
"${CC:-cc}" "$@" -std=c99 -Wall -Wextra -Werror -pedantic -fsanitize=address,undefined -g \
 -I"$root/source" "$root/source/controller.c" "$root/source/power_policy.c" "$root/tests/test_power_policy.c" -o "$bin"
"$bin"
