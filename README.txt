AETHERHEN v1.3 — PS4 12.00–14.02 LOCAL HOST
==========================================

This package combines the AETHERHEN retro launch screen with the Wobkot +
Afterglow PS4 browser exploit host source tree.

SUPPORTED PS4 FIRMWARES
-----------------------
12.00, 12.02, 12.50, 12.52, 13.00, 13.02, 13.04, 13.50, 13.52, 14.00, 14.02.

The AETHERHEN selector routes 12.00–13.52 to the AETHERHEN-branded exploit launcher (the underlying upstream exploit engine remains bundled). It routes
14.00 and 14.02 to the Wobkot + Afterglow combined chain. The exploit code
checks the actual console firmware and refuses a firmware without matching
tables; choosing a label does not bypass that check.

WHAT IS INCLUDED
----------------
- AETHERHEN retro launch screen and embedded background artwork.
- Wobkot browser primitive and Afterglow browser/kernel chain files.
- Eleven firmware-specific Afterglow patch sets (12.00–14.02).
- GoldHEN and ps4-hen payload files supplied with the upstream project.
- Offline application-cache manifests and local HTTP host.
- Upstream source documentation and license notices.

STARTING THE LOCAL HOST (WINDOWS)
---------------------------------
1. Extract this entire ZIP to a folder on your PC.
2. Keep the PC and PS4 connected to the same local network.
3. Double-click start.cmd (or run: py host.py).
4. Allow Python through Windows Firewall on your private network if asked.
5. On the PS4 browser, open the HTTP address printed by host.py.
6. Select the exact firmware shown by your PS4. For 12.xx/13.xx, choose
   GoldHEN or ps4-hen on the Afterglow page. The 14.00/14.02 combined route
   starts its configured GoldHEN path.

OFFLINE USE
-----------
The host is served from your PC over your local network. Internet access is
not required once the complete folder is on the PC. The PS4 must still be able
to reach the PC over the local network. The browser's application cache stores
the chain resources after the first successful load.

IMPORTANT
---------
- Select only the firmware actually installed on the PS4.
- Exploit attempts can crash or freeze the console. Save your work and close
  games/apps first. Follow the upstream recovery guidance before retrying.
- Static file checks do not prove a successful exploit on physical hardware.
  This package has not been tested on every PS4 or every listed firmware by
  the AETHERHEN packager.
- The upstream Afterglow README reports hardware confirmations for its eleven
  listed firmware versions; community reports still describe occasional
  failures/retries, so no success rate is guaranteed.
- GoldHEN is the default payload in the combined route; the Afterglow page
  lets you choose GoldHEN or ps4-hen.

UPSTREAM SOURCE AND LICENSES
----------------------------
Source: https://github.com/odiecay/pwn
Wobkot: MIT (LICENSE.txt)
Afterglow: AGPL-3.0 (LICENSE-AGPL-3.0.txt and afterglow/LICENSE)
Third-party payloads and components retain their respective terms; see
THIRD_PARTY.md, PAYLOADS.md, and afterglow/TECHNICAL.md.

Keep all license and source notices intact. The AETHERHEN UI is the custom
launch screen layered over the upstream engine.
