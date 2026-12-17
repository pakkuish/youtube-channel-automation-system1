#!/bin/bash
# Resumable free image-generation queue (skips finished scenes). Safe to re-run after a restart.
cd /home/user/yt-studio
PY=/home/user/tools/imggen/venv/bin/python
pgrep -f gen_episode.py >/dev/null && { echo "already running"; exit 0; }
for e in "EP005-yoghurt-thief EP005" "EP006-secret-santa EP006" "EP007-microwave-noodles EP007" "EP008-pizza-friday EP008" "EP009-mince-pies EP009" "EP010-hot-chocolate EP010" "EP011-crisps EP011" "EP012-sprouts EP012" "EP013-sandwich EP013" "EP014-cheese EP014" "EP015-pigs-in-blankets EP015" "EP016-christmas-pudding EP016" "EP017-turkey-sandwich EP017" "EP018-chocolate-tin EP018" "EP019-snack-drawer EP019" "EP020-toast EP020" "EP021-trifle EP021" "EP022-sausage-roll EP022" "EP023-doughnut EP023" "EP024-lunchbox EP024" "EP025-soup EP025" "EP026-chocolate EP026" "EP027-flapjack EP027" "EP028-chilli EP028" "EP029-cake EP029" "EP030-salad EP030" "EP031-pizza-vote EP031" "EP032-curry EP032" "EP033-porridge EP033" "EP034-pretzels EP034" "EP035-waffles EP035" "EP036-croissant EP036" "EP037-samosa EP037" "EP038-pancake EP038" "EP039-muffin EP039" "EP040-cupcake EP040" "EP041-taco EP041" "EP042-scone EP042" "EP043-brownie EP043" "EP044-nachos EP044" "EP045-bagel EP045" "EP046-banana-bread EP046" "EP047-eclair EP047" "EP048-flan EP048" "EP049-crumpet EP049" "EP050-cheesecake EP050" "EP051-jam-tart EP051" "EP052-toffee EP052" "EP053-scotch-egg EP053" "EP054-kiwi EP054" "EP055-hot-cross-bun EP055" "EP056-jaffa-cake EP056" "EP057-custard-cream EP057" "EP058-bakewell-tart EP058" "EP059-eccles-cake EP059" "EP060-victoria-sponge EP060" "EP061-pork-pie EP061" "EP062-battenberg EP062" "EP063-welsh-cakes EP063"; do
  set -- $e; mkdir -p art/$2/scenes
  $PY pipeline/gen_episode.py episodes/$1 art/$2/scenes >> art/queue.log 2>&1
done
