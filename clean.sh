#!/bin/sh
# Shortcut for clean_episodes.py, from any folder:
#   ./clean.sh                  lihat dulu, belum menghapus
#   ./clean.sh --hapus          hapus build dan cache episode yang selesai
#   ./clean.sh 13 14 --hapus    hanya episode ini
exec python3 "$(dirname "$0")/clean_episodes.py" "$@"
