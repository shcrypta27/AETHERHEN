AETHERHEN v1.1 — COMPLETE WINDOWS HOST
======================================

OVERVIEW
--------
AETHERHEN is a local web host for the odiecay/pwn project, combining Wobkot
and Afterglow. The retro landing page now offers all eleven firmware versions
listed by the vendored Afterglow engine, from 12.00 through 14.02.

SUPPORTED CONFIGURATION
-----------------------
- Target console: PlayStation 4
- Firmware: 12.00, 12.02, 12.50, 12.52, 13.00, 13.02, 13.04, 13.50,
  13.52, 14.00, 14.02
- Host computer: Windows 10/11 with Python 3
- Network: PC and PS4 must be on the same local network
- Browser entry point: the LAN URL printed by start.cmd / host.py

FIRMWARE ROUTING
----------------
- PS4 12.00–13.52: Afterglow browser + kernel chain.
- PS4 14.00–14.02: Wobkot browser primitive + Afterglow kernel chain,
  with the Afterglow page as the fallback.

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
is available. The second command checks that the local HTTP server can serve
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
- Upstream Afterglow documentation reports hardware confirmations for all
  eleven listed firmwares, but success is not guaranteed on every console or
  every attempt. Reddit/community reports include occasional retries/failures.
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
The AETHERHEN landing page and Windows documentation are project additions.
