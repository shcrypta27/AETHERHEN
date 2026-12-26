AETHERHEN v1.5.1 — PS4 BROWSER HOST
================================

OVERVIEW
--------
AETHERHEN v1.5.1 bundles browser-host routes for PS4 firmware 9.00–14.05.
The Afterglow files list firmware 12.00–14.02. Older Wobkot/Lapse routes
cover 9.00–11.52 and include the compatible payload file at
src/ps4/payload.bin.

FIRMWARE ROUTES
---------------
- 9.00–11.52: legacy Wobkot/Lapse route; src/ps4/payload.bin is included.
- 12.00–13.52: Afterglow route.
- 14.00–14.02: combined Wobkot + Afterglow route is included, along with
  the Afterglow route. Treat the combined route as experimental until it
  has been tested on your own console and firmware.

- 14.04: dedicated route at fw1404/index.html.
- 14.05: dedicated route at fw1405/index.html; static integration only, no physical-console test.

IMPORTANT FILE STATUS
---------------------
The ZIP includes src/ps4/payload.bin for the legacy route. Its presence is a
packaging check only; compatibility and successful execution still require
verification on the intended PS4 firmware and hardware.

OFFLINE CACHE
-------------
Classic Application Cache manifests cover the root page, firmware start pages,
and the legacy engine assets used by the 9.xx–11.xx routes. Afterglow and FW
14.04 also have route-specific manifests; the FW 14.04 manifest is generated
from its service-worker asset list and includes cache-busted script and worker
URLs. The local Windows host serves .appcache with the required
text/cache-manifest MIME type.
Application Cache is deprecated; offline operation is not guaranteed.
The PS4 must first load the site and resources successfully. Cache quota,
manifest MIME type, GitHub Pages behavior and actual PS4 browser support can
affect the result.

From the project root on Windows, run:
    py tools/manifest.py --write
    py tools/manifest.py --check
    py tools/check.py

A successful manifest check confirms manifest consistency only. The project checker validates local references, manifest entries, routing,
and JavaScript syntax. JavaScript syntax/routing checks may be skipped if
Node.js is not installed.

HARDWARE TESTING
----------------
A file or manifest check does NOT prove that an exploit or payload works on a
physical PS4. The firmware list describes routes present in the package, not a
100% compatibility guarantee. Results can vary by console model, system state,
browser memory and firmware. Save your work before testing and use only files
whose origin and compatibility you trust.

STARTING THE WINDOWS HOST
-------------------------
1. Extract the complete folder.
2. Install Python 3 if needed.
3. Run start.cmd, or follow the instructions in README_AETHERHEN.txt.
4. Keep the host window open.
5. Open the LAN URL printed by the host in the PS4 browser.

See README.md, README_AETHERHEN.txt, PAYLOADS.md and the relevant
subdirectory README files for details.
