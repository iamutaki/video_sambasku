#!/bin/sh
# Shortcut for clean_episodes.py, works from any folder:
#   ./clean.sh                   preview, nothing is deleted
#   ./clean.sh --delete          delete build files, caches and videos of finished episodes
#   ./clean.sh 13 14 --delete    only these episodes
exec python3 "$(dirname "$0")/clean_episodes.py" "$@"
