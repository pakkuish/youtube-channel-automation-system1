#!/bin/bash
# Resumable free image-generation queue (skips finished scenes). Safe to re-run after a restart.
cd /home/user/yt-studio
PY=/home/user/tools/imggen/venv/bin/python
pgrep -f gen_episode.py >/dev/null && { echo "already running"; exit 0; }
(
  $PY pipeline/gen_episode.py episodes/EP001-lasagna art/EP001/gen
  $PY pipeline/gen_episode.py episodes/EP002-smart-fridge art/EP002/scenes
) >> art/queue.log 2>&1
