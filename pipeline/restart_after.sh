#!/bin/bash
# Wait for a scene file, then restart the image queue so it picks up redraws/new episodes.
cd /home/user/youtube-channel-automation-system1
while [ ! -f "$1" ]; do sleep 20; done
sleep 5
pkill -f "pipeline/run_queue.sh"; pkill -f gen_episode.py; sleep 2
exec bash pipeline/run_queue.sh
