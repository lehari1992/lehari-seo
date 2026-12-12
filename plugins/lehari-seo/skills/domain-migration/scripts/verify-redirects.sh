#!/usr/bin/env bash
# Usage: bash scripts/verify-redirects.sh seo/redirect-map.csv
# HTTP_MAX_HOPS=2 allows a staging or edge-proxy transition with two permanent hops.
set -uo pipefail
MAP="${1:-seo/redirect-map.csv}"
HTTP_MAX_HOPS="${HTTP_MAX_HOPS:-1}"
pass=0; fail=0

if [[ ! -r "$MAP" || ! "$HTTP_MAX_HOPS" =~ ^[1-5]$ ]]; then
  echo 'Expected a readable redirect map and HTTP_MAX_HOPS between 1 and 5.' >&2
  exit 2
fi

valid_url() {
  [[ "$1" =~ ^https?://[^/@\?#[:space:]]+(/[^[:space:]#]*)?$ ]]
}

check() {
  local old="$1" new="$2" current="$1" response code loc hop
  for ((hop=0; hop<=HTTP_MAX_HOPS; hop++)); do
    response=$(curl -q --silent --show-error --connect-timeout 5 --max-time 10 \
      --proto '=http,https' -o /dev/null -w '%{http_code} %{redirect_url}\n' -- "$current") || return 1
    read -r code loc <<< "$response"
    if [[ "$code" == 200 && "$current" == "$new" && "$hop" -gt 0 ]]; then
      return 0
    fi
    if [[ ! "$code" =~ ^30[18]$ ]] || ! valid_url "$loc"; then
      return 1
    fi
    # Follow only hops among the two declared hosts and the same HTTPS/HTTP URLs.
    local authority="${loc#*://}" old_authority="${old#*://}" new_authority="${new#*://}"
    if [[ "${authority%%/*}" != "${old_authority%%/*}" && "${authority%%/*}" != "${new_authority%%/*}" ]]; then
      return 1
    fi
    current="$loc"
  done
  return 1
}

while IFS=, read -r old new extra || [[ -n "${old:-}" ]]; do
  old="${old%$'\r'}"; new="${new%$'\r'}"
  [[ -z "$old$new" || ( "$old" == old_url && "$new" == new_url ) ]] && continue
  if [[ -z "$extra" ]] && valid_url "$old" && valid_url "$new" && check "$old" "$new"; then
    pass=$((pass + 1))
  else
    fail=$((fail + 1))
    printf 'FAIL %s -> %s\n' "$old" "$new" >&2
  fi
done < "$MAP"

echo "$pass passed, $fail failed"
[[ "$pass" -gt 0 && "$fail" -eq 0 ]]
