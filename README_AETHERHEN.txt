AETHERHEN v1.5.1 — COMPLETE PS4 HOST
======================================

OVERVIEW
--------
AETHERHEN is a local web host for the odiecay/pwn project, combining Wobkot
and Afterglow. The landing page includes routes from 9.00 through 14.05. The vendored
Afterglow engine lists eleven firmware versions from 12.00 through 14.02.
A listed route is not a guarantee of success on every console.

SUPPORTED CONFIGURATION
-----------------------
- Target console: PlayStation 4
- Firmware routes: 9.00–11.52, 12.00, 12.02, 12.50, 12.52, 13.00,
  13.02, 13.04, 13.50, 13.52, 14.00, 14.02, 14.04, 14.05
- Host computer: Windows 10/11 with Python 3
- Network: PC and PS4 must be on the same local network
- Browser entry point: the LAN URL printed by start.cmd / host.py

FIRMWARE ROUTING
----------------
- PS4 12.00–13.52: Afterglow browser + kernel chain.
- PS4 14.00–14.02: combined Wobkot + Afterglow route is included; treat it
  as experimental until verified on the target console. The separate
  Afterglow route is also present.

- PS4 14.04: dedicated route at fw1404/index.html.
- PS4 14.05: dedicated route at fw1405/index.html using the supplied
  mansoor0x/exlpo source files. Static integration checks passed; no
  physical-console test was run.

The firmware selector is a launcher, not a separate exploit. The selected
page detects the actual PS4 firmware and uses its matching offsets and patch
set. Unsupported firmware versions are refused by the engine.

START THE WINDOWS HOST
----------------------
1. Extract the entire AETHERHEN folder.
2. Install Python 3 for Windows if it is not already installed.
3. Double-click start.cmd.
4. If Windows Firewall asks, allow Python on your Private network only.
5. Keep the command window open while using the host.
6. On the PS4 browser, open the HTTP address printed in the command window.
7. Select the exact firmware installed on the console. On 12.xx/13.xx,
   choose GoldHEN or ps4-hen on the Afterglow page.

OFFLINE CACHE
-------------
This v1.5.1 package includes classic Application Cache manifests for compatible
legacy PS4 browsers. The root manifest covers the launcher, firmware start
pages and selected legacy engine assets for 9.xx–11.xx. Afterglow and FW 14.04
also have route-specific manifests; FW 14.04 assets are generated from its
service-worker list. Wait until the cache reaches 100% before disconnecting the
network. Application Cache is
deprecated and offline behavior is not guaranteed. After changing files, run:
    py tools/manifest.py --write
    py tools/manifest.py --check
Then test offline loading on the actual PS4 browser. A passing manifest check
only confirms that the manifest matches the files on disk.

STOPPING THE HOST
-----------------
Press Ctrl+C in the command window. If prompted, close the window afterward.

LOCAL CHECKS
------------
From this folder, run:

    py tools/check.py
    py host.py --self-test

The first command checks required files, local HTML references, cache manifests,
the vendored Afterglow lock, firmware routing, and JavaScript syntax when Node.js
is available. In this supplied ZIP it should report that the optional legacy PS4 payload
is present at src/ps4/payload.bin. The second command checks that the local HTTP server can serve
the key pages and binary resources.

If the Windows Python launcher "py" is unavailable, try:

    python tools/check.py
    python host.py --self-test

IMPORTANT LIMITATIONS
---------------------
- A passing Windows file/server check does NOT prove that the exploit works on
  a physical PS4.
- Exploit attempts can freeze or restart a console. Save data and close games
  before any attempt. Follow the upstream project guidance for recovery and
  retry behavior.
- Afterglow's bundled README records reported hardware runs for the listed
  firmware versions. Those reports are not independent verification of this
  AETHERHEN ZIP, and success is not guaranteed on every console or attempt.
- The 14.02 offset table includes values described in the source comments as
  carried over from 14.00; this package does not establish that every 14.02
  address has been independently measured on every hardware revision.
- Do not select a firmware different from the one actually installed.

UPSTREAM SOURCE AND LICENSES
----------------------------
Main project: https://github.com/odiecay/pwn

The original upstream files and license notices are retained. See:
- LICENSE.txt
- LICENSE-AGPL-3.0.txt
- THIRD_PARTY.md
- PAYLOADS.md
- afterglow/LICENSE
- afterglow/LICENSE-raw13g
- afterglow/README.md
- afterglow/TECHNICAL.md

Do not remove the license or attribution files when redistributing this folder.
The AETHERHEN landing page and Windows documentation are project additions. See FW1405-INTEGRATION-STATUS.txt for the 14.05 integration and test limits.


OLDER FIRMWARE ROUTING ADDITION
- 9.00, 9.03, 9.04, 9.50, 9.51 and 9.60 route to the supplied PS4 AIO 900
  PSFree/Lapse host.
- 10.00, 10.01, 10.50, 10.70, 10.71, 11.00 and 11.02 route to the supplied
  PS4 AIO CSSFontFace host.
- 11.50 and 11.52 route to the supplied PS4 AIO Slopkit host.
- The complete upstream PS4 AIO source tree is retained under
  third_party/ps4aio/ps4aio-main, including its scripts, payloads, assets,
  modules and license files. Do not remove individual dependencies.
- The 14.02 AETHERHEN exploit files were not edited by this integration.
- These are upstream host routes, not a claim that every firmware/payload
  combination has been tested on hardware. Check each upstream host's
  firmware table and requirements before use.
- Older-firmware hosts use their upstream interface; this integration does
  not yet embed their live exploit console into AETHERHEN's own visual shell.
