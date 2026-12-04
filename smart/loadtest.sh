#!/usr/bin/env bash
set -euo pipefail
mkdir -p ../results
first=1
for hz in 2 10 30 60 100 150 200 300; do
  HZ=$hz DURATION=30 UPLINK_KBPS=1000 MAX_ROWS=2000 docker compose up -d
  sleep 34
  docker compose stop sensors
  sleep 5
  if [ "$first" = 1 ]; then
    docker compose exec -T collector python stats.py --csv > ../results/load.csv
    first=0
  else
    docker compose exec -T collector python stats.py --csv | tail -n 1 >> ../results/load.csv
  fi
  docker compose down -v
done
