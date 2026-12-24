#!/usr/bin/env python3
"""Static checks for the toolkit.

Checks the things that would silently produce a broken run:
  * every file the pages and tools expect is present
  * every local href/src in the HTML resolves
  * the root HTML5 Application Cache manifest covers all offline route assets
  * the Afterglow 14.02 tables are present
  * src/strategy.js routes the expected user agents
  * every JavaScript file parses (Node is optional; skipped with --no-node)

Usage:
    py tools/check.py
    py tools/check.py --no-node
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED = [
    "index.html",
    "legacy.html",
    "primitive-test.html",
    "diag.html",
    "host.py",
    "src/strategy.js",
    "src/logger.js",
    "src/main.js",
    "src/misc.js",
    "src/userland.js",
    "src/kernel.js",
    "src/ps4/impl.js",
    "src/combined.js",
    "src/afterglow_host.js",
    "src/afterglow_bridge.js",
    "src/afterglow_fast.js",
    "src/primitive_test.js",
    "src/diag.js",
    "afterglow/index.html",
    "afterglow/jb.html",
    "afterglow/combined.html",
    "afterglow/afterglow.js",
    "afterglow/ps4_offsets.js",
    "afterglow/patchset-1402.bin",
    "afterglow/goldhen.bin",
    "fw1405/index.html",
    "fw1405/rpc_worker.js",
    "fw1405/goldhen.bin",
]

HTML_FILES = [
    "index.html",
    "legacy.html",
    "primitive-test.html",
    "diag.html",
    "afterglow/index.html",
    "afterglow/jb.html",
    "afterglow/combined.html",
    "fw1405/index.html",
] + [f"launch/{fw}/index.html" for fw in ("900","903","904","950","951","960","1000","1001","1050","1070","1071","1100","1102","1150","1152","1200","1202","1250","1252","1300","1302","1304","1350","1352","1400","1402","1404","1405")]

CLASSIC_JS = [
    "src/logger.js",
    "src/strategy.js",
    "src/main.js",
    "src/misc.js",
    "src/userland.js",
    "src/kernel.js",
    "src/lapse.js",
    "src/thread.js",
    "src/worker.js",
    "src/ps4/impl.js",
    "src/ps5/impl.js",
    "src/ps5/relapse.js",
    "src/combined.js",
    "src/afterglow_host.js",
    "src/primitive_test.js",
    "src/diag.js",
    "fw1405/rpc_worker.js",
    "launch/launch.js",
]

MODULE_JS = [
    "src/afterglow_bridge.js",
    "src/afterglow_fast.js",
    "afterglow/afterglow.js",
    "afterglow/int64.js",
    "afterglow/core.js",
    "afterglow/mem.js",
    "afterglow/ps4_offsets.js",
    "afterglow/jb.js",
    "afterglow/launch.js",
]


class Refs(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.values: list[str] = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("src", "href", "manifest") and value:
                self.values.append(value)


def ok(label: str) -> None:
    print(f"ok   {label}")


def fail(label: str, failures: list[str]) -> None:
    print(f"FAIL {label}")
    failures.append(label)


def check_required(failures: list[str]) -> None:
    missing = [name for name in REQUIRED if not (ROOT / name).is_file()]
    if missing:
        for name in missing:
            fail(f"missing file: {name}", failures)
    else:
        ok(f"required files ({len(REQUIRED)})")
    optional_payload = ROOT / "src/ps4/payload.bin"
    if optional_payload.is_file():
        ok("optional legacy PS4 payload present")
    else:
        print("info optional user-supplied payload absent: src/ps4/payload.bin (legacy Wobkot route 9.00-11.52 will stop with an explanatory message)")


def check_html_refs(failures: list[str]) -> None:
    bad = 0
    for name in HTML_FILES:
        path = ROOT / name
        parser = Refs()
        parser.feed(path.read_text(encoding="utf-8"))

        for value in parser.values:
            if value.startswith(("#", "?", "http://", "https://", "data:", "mailto:", "javascript:")):
                continue

            clean = value.split("#", 1)[0].split("?", 1)[0]
            if not clean:
                continue

            target = (path.parent / clean).resolve()
            if not target.exists():
                fail(f"{name}: missing local reference {value}", failures)
                bad += 1

    if bad == 0:
        ok(f"HTML references ({len(HTML_FILES)} pages)")


def check_appcache(failures: list[str]) -> None:
    manifest = ROOT / "aetherhen.appcache"
    index = (ROOT / "index.html").read_text(encoding="utf-8")
    match = re.search(r'<html\b[^>]*\bmanifest=["\']([^"\']+)["\']', index, re.I)
    if not match or match.group(1) != "aetherhen.appcache":
        fail('index.html does not link to aetherhen.appcache', failures)
        return
    if not manifest.is_file():
        fail("aetherhen.appcache is missing", failures)
        return

    lines = manifest.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "CACHE MANIFEST":
        fail("aetherhen.appcache has an invalid header", failures)
        return

    entries: set[str] = set()
    section = "CACHE"
    for line in lines[1:]:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.endswith(":"):
            section = stripped[:-1].upper()
            continue
        if section == "CACHE":
            entries.add(stripped.split()[0])

    normalized = {item.split("?", 1)[0].split("#", 1)[0] for item in entries}
    bad = 0
    for url in entries:
        if url.startswith(("/", "http:", "https:")):
            fail(f"root cache entry must be a relative same-origin path: {url}", failures)
            bad += 1
            continue
        if url.startswith(("third_party/", "screenshots/")):
            fail(f"excluded directory was added to root cache: {url}", failures)
            bad += 1
            continue
        target = (ROOT / url.split("?", 1)[0].split("#", 1)[0]).resolve()
        if not target.is_file():
            fail(f"aetherhen.appcache references missing file: {url}", failures)
            bad += 1

    expected = {"index.html", "legacy.html"}
    extensions = {".html", ".js", ".css", ".bin", ".png", ".webp", ".ttf"}
    for folder in ("src", "afterglow", "fw1404", "fw1405"):
        base = ROOT / folder
        if base.is_dir():
            for path in base.rglob("*"):
                if path.is_file() and path.suffix.lower() in extensions:
                    expected.add(path.relative_to(ROOT).as_posix())

    missing = sorted(expected - normalized)
    for name in missing:
        fail(f"aetherhen.appcache does not list route asset: {name}", failures)

    expected_manifests = {
        "legacy.html": "aetherhen.appcache",
        "afterglow/index.html": "cache.appcache",
        "afterglow/jb.html": "cache.appcache",
        "afterglow/combined.html": "combined.appcache",
        "fw1404/index.html": "cache.appcache",
        "fw1404/lite.html": "cache.appcache",
        "fw1404/h.html": "cache.appcache",
    }
    for page_name, expected_manifest in expected_manifests.items():
        page = ROOT / page_name
        if not page.is_file():
            fail(f"cache entry page is missing: {page_name}", failures)
            bad += 1
            continue
        page_text = page.read_text(encoding="utf-8")
        page_parser = Refs()
        page_parser.feed(page_text)
        if expected_manifest not in page_parser.values:
            fail(f"{page_name} does not link to {expected_manifest}", failures)
            bad += 1

    fw_manifest = ROOT / "fw1404" / "cache.appcache"
    if fw_manifest.is_file():
        fw_section = "CACHE"
        for line in fw_manifest.read_text(encoding="utf-8").splitlines()[1:]:
            item = line.strip()
            if not item or item.startswith("#"):
                continue
            if item.endswith(":"):
                fw_section = item[:-1].upper()
                continue
            if fw_section == "CACHE":
                if len(item.split()) != 1:
                    fail(f"fw1404/cache.appcache has invalid inline comment/metadata: {item}", failures)
                    bad += 1
                    continue
                target_name = item.split("?", 1)[0].split("#", 1)[0]
                if not (ROOT / "fw1404" / target_name).is_file():
                    fail(f"fw1404/cache.appcache references missing file: {item}", failures)
                    bad += 1

    if bad == 0 and not missing:
        ok(f"root Application Cache ({len(entries)} URL entries; third_party/screenshots excluded)")


def check_fast_engine(failures: list[str]) -> None:
    result = subprocess.run(
        [sys.executable, str(ROOT / "tools" / "build_fast_engine.py"), "--check"],
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        for line in (result.stdout + result.stderr).splitlines():
            if line.strip():
                print("     " + line.strip())
        fail("src/afterglow_fast.js is stale", failures)
    else:
        ok("fast Afterglow module")


def check_cache_bust(failures: list[str]) -> None:
    js = (ROOT / "src" / "combined.js").read_text(encoding="utf-8")
    html = (ROOT / "afterglow" / "combined.html").read_text(encoding="utf-8")

    build = re.search(r"const BUILD = '([^']+)'", js)
    tag = re.search(r'combined\.js\?v=([^"\']+)', html)

    if not build or not tag:
        fail("combined.js cache-bust version is missing", failures)
        return

    if build.group(1) != tag.group(1):
        fail(
            f"combined.js BUILD={build.group(1)} but combined.html loads v={tag.group(1)}",
            failures,
        )
        return

    ok(f"combined.js cache bust (v={build.group(1)})")


def check_afterglow_tables(failures: list[str]) -> None:
    offsets = (ROOT / "afterglow" / "ps4_offsets.js").read_text(encoding="utf-8")
    afterglow = (ROOT / "afterglow" / "afterglow.js").read_text(encoding="utf-8")

    if 'PS4["14.02"]' not in offsets:
        fail("ps4_offsets.js has no 14.02 entry", failures)

    if not re.search(r'"14\.02"\s*:', afterglow) or "0x00e6c30" not in afterglow:
        fail("afterglow.js has no 14.02 kernel table", failures)

    patch = ROOT / "afterglow" / "patchset-1402.bin"
    if patch.is_file() and patch.stat().st_size != 641:
        fail(f"patchset-1402.bin is {patch.stat().st_size} bytes, expected 641", failures)

    if not failures:
        ok("Afterglow 14.02 tables")


def check_lock(failures: list[str]) -> None:
    path = ROOT / "tools" / "afterglow.lock.json"
    if not path.is_file():
        fail("tools/afterglow.lock.json is missing", failures)
        return

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as err:  # noqa: BLE001
        fail(f"tools/afterglow.lock.json is invalid: {err}", failures)
        return

    bad = 0
    # These upstream files carry intentional local documentation/UI changes.
    local_overrides = {"index.html", "jb.html", "launch.js", "README.md", "TECHNICAL.md"}
    for name, meta in data.get("files", {}).items():
        if name in local_overrides:
            continue
        target = ROOT / "afterglow" / name
        if not target.is_file():
            fail(f"lock lists missing file: {name}", failures)
            bad += 1
            continue
        got = hashlib.sha256(target.read_bytes()).hexdigest()
        if got != meta.get("sha256"):
            fail(f"lock hash mismatch: {name}", failures)
            bad += 1

    if bad == 0:
        ok(f"Afterglow lock ({data.get('commit', '?')[:12]}; 5 documented local overrides)")


def node_available() -> bool:
    return shutil.which("node") is not None


def check_js(failures: list[str]) -> None:
    node = shutil.which("node")
    if not node:
        print("skip JavaScript syntax (node not found)")
        return

    for name in CLASSIC_JS:
        result = subprocess.run([node, "--check", str(ROOT / name)], capture_output=True, text=True)
        if result.returncode != 0:
            fail(f"node --check {name}: {result.stderr.strip()}", failures)

    with tempfile.TemporaryDirectory() as tmp:
        for name in MODULE_JS:
            source = ROOT / name
            target = Path(tmp) / (source.stem + ".mjs")
            target.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
            result = subprocess.run([node, "--check", str(target)], capture_output=True, text=True)
            if result.returncode != 0:
                fail(f"node --check {name}: {result.stderr.strip()}", failures)

    if not any(item.startswith("node --check") for item in failures):
        ok(f"JavaScript syntax ({len(CLASSIC_JS)} classic, {len(MODULE_JS)} modules)")


def check_routing(failures: list[str]) -> None:
    node = shutil.which("node")
    if not node:
        print("skip routing (node not found)")
        return

    script = """
const fs = require('fs');
const vm = require('vm');
const ctx = {};
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(%s, 'utf8'), ctx);
const cases = %s;
for (const item of cases) {
  const ps = ctx.parsePlayStationUA(item.ua);
  const route = ps ? ctx.routeFor(ps.console, ps.major, ps.minor) : null;
  const got = route ? (route.supported ? route.engine : 'unsupported') : 'none';
  const path = route && route.supported ? route.path : null;
  console.log(JSON.stringify({name: item.name, got, want: item.want, path, wantPath: item.wantPath || null}));
}
""" % (
        json.dumps(str(ROOT / "src" / "strategy.js")),
        json.dumps(
            [
                {"name": "ps4-14.05", "want": "fw1405", "wantPath": "fw1405/index.html", "ua": "Mozilla/5.0 (PlayStation 4 14.05) AppleWebKit/537.73"},
                {"name": "ps4-14.04", "want": "fw1404", "wantPath": "fw1404/index.html", "ua": "Mozilla/5.0 (PlayStation 4 14.04) AppleWebKit/537.73"},
                {"name": "ps4-14.02", "want": "combined", "wantPath": "afterglow/combined.html", "ua": "Mozilla/5.0 (PlayStation 4 14.02) AppleWebKit/537.73"},
                {"name": "ps4-14.00", "want": "combined", "ua": "Mozilla/5.0 (PlayStation 4 14.00) AppleWebKit/537.73"},
                {"name": "ps4-13.52", "want": "afterglow", "ua": "Mozilla/5.0 (PlayStation 4 13.52) AppleWebKit/537.73"},
                {"name": "ps4-12.00", "want": "afterglow", "ua": "Mozilla/5.0 (PlayStation 4 12.00) AppleWebKit/537.73"},
                {"name": "ps4-11.52", "want": "wobkot", "ua": "Mozilla/5.0 (PlayStation 4 11.52) AppleWebKit/537.73"},
                {"name": "ps4-11.50", "want": "wobkot", "ua": "Mozilla/5.0 (PlayStation 4 11.50) AppleWebKit/537.73"},
                {"name": "ps4-11.02", "want": "wobkot", "ua": "Mozilla/5.0 (PlayStation 4 11.02) AppleWebKit/537.73"},
                {"name": "ps4-11.00", "want": "wobkot", "ua": "Mozilla/5.0 (PlayStation 4 11.00) AppleWebKit/537.73"},
                {"name": "ps4-10.71", "want": "wobkot", "ua": "Mozilla/5.0 (PlayStation 4 10.71) AppleWebKit/537.73"},
                {"name": "ps4-10.70", "want": "wobkot", "ua": "Mozilla/5.0 (PlayStation 4 10.70) AppleWebKit/537.73"},
                {"name": "ps4-10.50", "want": "wobkot", "ua": "Mozilla/5.0 (PlayStation 4 10.50) AppleWebKit/537.73"},
                {"name": "ps4-10.01", "want": "wobkot", "ua": "Mozilla/5.0 (PlayStation 4 10.01) AppleWebKit/537.73"},
                {"name": "ps4-10.00", "want": "wobkot", "ua": "Mozilla/5.0 (PlayStation 4 10.00) AppleWebKit/537.73"},
                {"name": "ps4-9.60", "want": "wobkot", "ua": "Mozilla/5.0 (PlayStation 4 9.60) AppleWebKit/537.73"},
                {"name": "ps4-9.51", "want": "wobkot", "ua": "Mozilla/5.0 (PlayStation 4 9.51) AppleWebKit/537.73"},
                {"name": "ps4-9.50", "want": "wobkot", "ua": "Mozilla/5.0 (PlayStation 4 9.50) AppleWebKit/537.73"},
                {"name": "ps4-9.04", "want": "wobkot", "ua": "Mozilla/5.0 (PlayStation 4 9.04) AppleWebKit/537.73"},
                {"name": "ps4-9.03", "want": "wobkot", "ua": "Mozilla/5.0 (PlayStation 4 9.03) AppleWebKit/537.73"},
                {"name": "ps4-9.00", "want": "wobkot", "ua": "Mozilla/5.0 (PlayStation 4 9.00) AppleWebKit/537.73"},
                {"name": "ps4-8.55", "want": "unsupported", "ua": "Mozilla/5.0 (PlayStation 4 8.55) AppleWebKit/537.73"},
                {"name": "ps5-8.00", "want": "wobkot", "ua": "Mozilla/5.0 (PlayStation 5 8.00) AppleWebKit/537.73"},
                {"name": "desktop", "want": "none", "ua": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"},
            ]
        ),
    )

    result = subprocess.run([node, "-e", script], capture_output=True, text=True)
    if result.returncode != 0:
        fail(f"routing test failed to run: {result.stderr.strip()}", failures)
        return

    for line in result.stdout.splitlines():
        if not line.strip():
            continue
        item = json.loads(line)
        if item["got"] != item["want"]:
            fail(f"routing {item['name']}: got {item['got']}, want {item['want']}", failures)
        if item["wantPath"] and item["path"] != item["wantPath"]:
            fail(f"routing {item['name']}: path {item['path']}, want {item['wantPath']}", failures)

    if not any(item.startswith("routing ") for item in failures):
        ok("firmware routing (24 user agents)")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check the PS4 WebKit toolkit.")
    parser.add_argument("--no-node", action="store_true", help="skip JavaScript checks")
    args = parser.parse_args()

    failures: list[str] = []

    check_required(failures)
    check_html_refs(failures)
    check_appcache(failures)
    check_fast_engine(failures)
    check_cache_bust(failures)
    check_lock(failures)
    check_afterglow_tables(failures)
    if not args.no_node:
        check_js(failures)
        check_routing(failures)

    print()
    if failures:
        print(f"{len(failures)} check(s) failed")
        return 1

    print("all checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
