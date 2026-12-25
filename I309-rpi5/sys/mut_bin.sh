#!/bin/bash
# usage: MUT_REAL=BINARY MUT_NAME=NAME mut_bin.sh ARGS...   the binary with --mutate=NAME added, for a script's --bin=
exec "$MUT_REAL" "$@" "--mutate=$MUT_NAME"
