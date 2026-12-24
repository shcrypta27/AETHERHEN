AETHERHEN v1.5 — PS4 BROWSER HOST
================================

OVERVIEW
--------
AETHERHEN v1.5 bundles browser-host routes for PS4 firmware 9.00–14.05.
The Afterglow files list firmware 12.00–14.02. Older Wobkot/Lapse routes
cover 9.00–11.52 but require a real, compatible payload at
src/ps4/payload.bin.

FIRMWARE ROUTES
---------------
- 9.00–11.52: legacy Wobkot/Lapse route; requires src/ps4/payload.bin.
- 12.00–13.52: Afterglow route.
- 14.00–14.02: combined Wobkot + Afterglow route is included, along with
  the Afterglow route. Treat the combined route as experimental until it
  has been tested on your own console and firmware.

- 14.04: dedicated route at fw1404/index.html.
- 14.05: dedicated route at fw1405/index.html; static integration only, no physical-console test.

IMPORTANT FILE STATUS
---------------------
This ZIP does NOT contain src/ps4/payload.bin. The legacy route is therefore
not complete out of the box. Do not create an empty or dummy file: a valid
payload must be supplied separately and must match the intended use.

OFFLINE CACHE
-------------
Classic Application Cache manifests are included for compatible legacy PS4
browsers. Application Cache is deprecated; offline operation is not guaranteed.
The PS4 must first load the site and resources successfully. Cache quota,
manifest MIME type, GitHub Pages behavior and actual PS4 browser support can
affect the result.

From the project root on Windows, run:
    py tools/manifest.py --write
    py tools/manifest.py --check
    py tools/check.py

A successful manifest check confirms manifest consistency only. The project
checker may still report the missing src/ps4/payload.bin file. JavaScript
syntax/routing checks may be skipped if Node.js is not installed.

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
