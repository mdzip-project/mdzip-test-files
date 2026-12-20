#!/bin/sh
# Git doesn't keep the read-only flag. Run this after cloning:
#   sh edge-cases/read-only/make-read-only.sh
cd "$(dirname "$0")" || exit 1
for f in ro_*.mdz; do
  chmod a-w "$f" && echo "Read-only: $f"
done
