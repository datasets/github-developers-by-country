#!/bin/sh
# Download GitHub Innovation Graph developers and languages files and DataHub's country list into archive/raw/
# (not committed).
set -eu
cd "$(dirname "$0")/.."
mkdir -p archive/raw
UA="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
for f in developers.csv languages.csv; do
  curl -sSf -A "$UA" -o "archive/raw/$f" "https://raw.githubusercontent.com/github/innovationgraph/main/data/$f"
done
curl -sSf -A "$UA" -o archive/raw/country-list.csv https://raw.githubusercontent.com/datasets/country-list/main/data.csv
