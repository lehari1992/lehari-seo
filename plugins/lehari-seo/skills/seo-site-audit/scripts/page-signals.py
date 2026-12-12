#!/usr/bin/env python3
"""Inspect an exported HTML page and compare two SEO signal snapshots offline."""

import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import urlsplit


FORMAT_VERSION = 1
SIGNALS = (
    "status", "title", "headings_h1", "canonical", "alternates",
    "robots_meta", "x_robots_tag", "json_ld_types", "json_ld_errors",
)


def reject_json_constant(value):
    raise ValueError(f"invalid JSON constant {value}")


def schema_types(document):
    pending = [document]
    types = set()
    while pending:
        entry = pending.pop()
        if isinstance(entry, dict):
            values = entry.get("@type", [])
            if isinstance(values, str):
                values = [values]
            if isinstance(values, list):
                types.update(value for value in values if isinstance(value, str))
            pending.extend(value for key, value in entry.items() if key != "@context")
        elif isinstance(entry, list):
            pending.extend(entry)
    return types


class PageSignals(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.values = {
            "title": [], "headings_h1": [], "canonical": [], "alternates": [],
            "robots_meta": [], "json_ld_types": [], "json_ld_errors": [],
        }
        self.capture = None
        self.buffer = []
        self.json_block = 0
        self.inert = []

    def handle_starttag(self, tag, attrs):
        if tag in {"svg", "template", "math"}:
            self.inert.append(tag)
        if self.inert:
            return
        properties = {key: value or "" for key, value in attrs}
        if tag in {"title", "h1"}:
            self.finish_capture()
            self.capture = tag
        elif tag == "script" and properties.get("type", "").strip().lower() == "application/ld+json":
            self.finish_capture()
            self.capture = tag
            self.json_block += 1
        elif tag == "link":
            relation = properties.get("rel", "").lower().split()
            target = properties.get("href", "").strip()
            if "canonical" in relation:
                self.values["canonical"].append(target)
            if "alternate" in relation and "hreflang" in properties:
                self.values["alternates"].append([properties["hreflang"].strip().lower(), target])
        elif tag == "meta":
            name = properties.get("name", "").strip().lower()
            if name in {"robots", "googlebot", "bingbot", "googlebot-news"}:
                directive = " ".join(properties.get("content", "").lower().split())
                self.values["robots_meta"].append([name, directive])

    def handle_data(self, data):
        if self.capture and not self.inert:
            self.buffer.append(data)

    def handle_endtag(self, tag):
        if self.inert:
            if tag == self.inert[-1]:
                self.inert.pop()
            return
        if self.capture == tag:
            self.finish_capture()

    def finish_capture(self):
        if self.capture in {"title", "h1"}:
            key = "title" if self.capture == "title" else "headings_h1"
            self.values[key].append(" ".join("".join(self.buffer).split()))
        elif self.capture == "script":
            try:
                document = json.loads("".join(self.buffer), parse_constant=reject_json_constant)
                if not isinstance(document, (dict, list)):
                    raise ValueError("JSON-LD root must be an object or array")
                self.values["json_ld_types"].extend(schema_types(document))
            except (ValueError, RecursionError) as error:
                self.values["json_ld_errors"].append({"block": self.json_block, "error": str(error)})
        self.capture = None
        self.buffer.clear()

    def snapshot(self, url, status, header_values):
        self.close()
        self.finish_capture()
        for key in ("canonical", "alternates", "robots_meta"):
            self.values[key].sort()
        self.values["json_ld_types"] = sorted(set(self.values["json_ld_types"]))
        return {
            "format_version": FORMAT_VERSION, "url": url, "status": status,
            "x_robots_tag": sorted(" ".join(value.lower().split()) for value in header_values)
            if header_values is not None else None,
            **self.values,
        }


def inspect(path, url, status=None, header_values=None):
    target = urlsplit(url)
    if (
        target.scheme not in {"http", "https"} or not target.hostname or target.fragment
        or target.username is not None or target.password is not None
        or any(char.isspace() for char in url)
    ):
        raise ValueError("use an absolute HTTP(S) URL without credentials or a fragment")
    if status is not None and not 100 <= status <= 599:
        raise ValueError("status must be a valid HTTP code")
    parser = PageSignals()
    parser.feed(path.read_text(encoding="utf-8-sig"))
    return parser.snapshot(url, status, header_values)


def load_snapshot(path):
    snapshot = json.loads(path.read_text(encoding="utf-8"))
    if (
        not isinstance(snapshot, dict) or snapshot.get("format_version") != FORMAT_VERSION
        or not isinstance(snapshot.get("url"), str)
        or any(key not in snapshot for key in SIGNALS)
    ):
        raise ValueError(f"unsupported or incomplete snapshot in {path}")
    return snapshot


def compare(before, after):
    if before["url"] != after["url"]:
        raise ValueError("the URL must match for both snapshots")
    changes = []
    unavailable = []
    for signal in SIGNALS:
        old, new = before[signal], after[signal]
        if old is None or new is None:
            unavailable.append(signal)
        elif old != new:
            changes.append({"signal": signal, "before": old, "after": new})
    return {"url": before["url"], "changes": changes, "unavailable": unavailable}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    observe = commands.add_parser("inspect", help="read a local rendered HTML capture")
    observe.add_argument("file", type=Path)
    observe.add_argument("--url", required=True)
    observe.add_argument("--status", type=int)
    headers = observe.add_mutually_exclusive_group()
    headers.add_argument("--x-robots-tag", action="append", help="repeat for multiple observed values")
    headers.add_argument("--no-x-robots-tag", action="store_true", help="declare the header was checked and absent")
    drift = commands.add_parser("compare", help="compare compatible snapshots of the same URL")
    drift.add_argument("before", type=Path)
    drift.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "inspect":
            observed_headers = [] if args.no_x_robots_tag else args.x_robots_tag
            result = inspect(args.file, args.url, args.status, observed_headers)
        else:
            result = compare(load_snapshot(args.before), load_snapshot(args.after))
    except (OSError, ValueError) as error:
        parser.exit(2, f"Page signals: {error}\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
