#!/bin/bash
# Unpack each DIR/<id>/src.bin (arXiv e-print) into DIR/<id>/tex/. Handles tar(.gz), single gzip file, and PDF-only.
# The downloads are untrusted data: nothing is executed, tar runs with --no-same-owner and -P off. Usage: extract_src.sh DIR
DIR="$1"
for d in "$DIR"/*/; do
  b="$d/src.bin"; [ -e "$b" ] || continue
  [ -d "$d/tex" ] && continue
  mkdir -p "$d/tex"
  t=$(file -b "$b")
  case "$t" in
    *"gzip compressed"*)
      if tar -tzf "$b" >/dev/null 2>&1; then tar -xzf "$b" -C "$d/tex" --no-same-owner 2>/dev/null; kind=tar.gz
      else gunzip -c "$b" > "$d/tex/main.tex" 2>/dev/null; kind=gz; fi ;;
    *"tar archive"*) tar -xf "$b" -C "$d/tex" --no-same-owner 2>/dev/null; kind=tar ;;
    *PDF*) kind=pdf-only ;;
    *) cp "$b" "$d/tex/main.tex"; kind="other: $t" ;;
  esac
  echo "$(basename "$d")	$kind	$(find "$d/tex" -type f | wc -l) files"
done
