#!/usr/bin/env python3
"""Rank query-page opportunities in one comparable Search Console export."""

import argparse
import csv
import json
import math
from pathlib import Path
from urllib.parse import urlsplit


FIELDS = {"query", "page", "clicks", "impressions", "position"}


def count(value, field, line):
    try:
        number = int(value)
    except (TypeError, ValueError) as error:
        raise ValueError(f"row {line}: {field} must be a whole number") from error
    if number < 0:
        raise ValueError(f"row {line}: {field} must be nonnegative")
    return number


def observations(csv_path):
    seen = set()
    with csv_path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = FIELDS - set(reader.fieldnames or ())
        if missing:
            raise ValueError(f"missing columns: {', '.join(sorted(missing))}")
        for line, row in enumerate(reader, 2):
            query = (row['query'] or '').strip()
            page = (row['page'] or '').strip()
            parsed = urlsplit(page)
            if not query or parsed.scheme not in {'http', 'https'} or not parsed.hostname:
                raise ValueError(f"row {line}: expected a query and an absolute HTTP(S) page URL")
            if parsed.username is not None or parsed.password is not None or parsed.fragment:
                raise ValueError(f"row {line}: page URL must have no user credentials or fragment")
            key = (query, page)
            if key in seen:
                raise ValueError(f"row {line}: duplicate query-page pair; export one comparable slice")
            seen.add(key)
            clicks = count(row['clicks'], 'clicks', line)
            impressions = count(row['impressions'], 'impressions', line)
            if clicks > impressions:
                raise ValueError(f"row {line}: clicks exceed impressions")
            if impressions == 0:
                continue
            try:
                position = float(row['position'])
            except (TypeError, ValueError) as error:
                raise ValueError(f"row {line}: position must be numeric") from error
            if not math.isfinite(position) or position < 1:
                raise ValueError(f"row {line}: position must be finite and at least 1")
            yield query, page, clicks, impressions, position


def ranked_opportunities(rows, *, min_impressions, max_position, target_ctr):
    output = []
    for query, page, clicks, impressions, position in rows:
        if impressions < min_impressions or not 5 <= position <= max_position:
            continue
        observed_ctr = clicks / impressions
        gap = target_ctr * impressions - clicks
        if gap <= 0:
            continue
        output.append(dict(query=query, page=page, clicks=clicks, impressions=impressions,
                           position=position, observed_ctr=round(observed_ctr, 6),
                           hypothetical_additional_clicks=round(gap, 2)))
    return sorted(output, key=lambda row: (-row['hypothetical_additional_clicks'],
                                           row['position'], row['query'], row['page']))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', type=Path)
    parser.add_argument('--min-impressions', type=int, default=100)
    parser.add_argument('--max-position', type=float, default=20)
    parser.add_argument('--target-ctr', type=float, required=True,
                        help='Scenario click-through rate as a decimal, for example 0.05 for 5%%.')
    parser.add_argument('--limit', type=int, default=25)
    args = parser.parse_args()
    if not (0 < args.target_ctr <= 1 and math.isfinite(args.max_position)
            and args.max_position >= 5 and args.limit >= 1 and args.min_impressions >= 1):
        parser.error('expected positive limits, a finite max position >= 5, and target CTR in (0, 1]')
    try:
        rows = ranked_opportunities(observations(args.file), min_impressions=args.min_impressions,
                                    max_position=args.max_position, target_ctr=args.target_ctr)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(2, f'Could not read Search Console export: {error}\n')
    print(json.dumps(dict(estimate='scenario, not a forecast', target_ctr=args.target_ctr,
                          matching_rows=len(rows), rows=rows[:args.limit]), indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
