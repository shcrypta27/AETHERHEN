# Payloads — AETHERHEN v1.5

## PS4 9.00–11.52 — Wobkot / Lapse

The legacy route expects a raw payload at `src/ps4/payload.bin`.

The ZIP now includes `src/ps4/payload.bin`, copied byte-for-byte from
`afterglow/goldhen.bin` (GoldHEN v2.4b18.14). Its SHA-256 is:
`c5480587d99efc2e3cc132352d9b7cf052dd3068280f1686e7fbb37d57e9ba8b`.
This resolves the missing-file dependency in the legacy loader. The binary's
presence and hash establish packaging integrity, not successful execution or
compatibility on every firmware and console model.

## PS4 12.00–14.02 — Afterglow

The archive includes firmware-specific patch-set files for the following
versions:
- `afterglow/patchset-1200.bin` — 12.00
- `afterglow/patchset-1202.bin` — 12.02
- `afterglow/patchset-1250.bin` — 12.50
- `afterglow/patchset-1252.bin` — 12.52
- `afterglow/patchset-1300.bin` — 13.00
- `afterglow/patchset-1302.bin` — 13.02
- `afterglow/patchset-1304.bin` — 13.04
- `afterglow/patchset-1350.bin` — 13.50
- `afterglow/patchset-1352.bin` — 13.52
- `afterglow/patchset-1400.bin` — 14.00
- `afterglow/patchset-1402.bin` — 14.02

The presence of a patch-set file confirms only that the file is bundled; it
does not prove successful execution on every PS4 model or hardware revision.

Payloads:
- `afterglow/goldhen.bin` — GoldHEN v2.4b18.14
- `afterglow/hen.bin` — ps4-hen

## PS4 14.05 — dedicated route

The archive includes the dedicated `fw1405/` route from the supplied TakeOffOxy
14.05 source package. The entry page uses:
- `fw1405/f.ttf` — font data loaded by the browser runtime.
- `fw1405/rpc_worker.js` — worker used by the browser runtime.
- `fw1405/goldhen.bin` — bundled GoldHEN v2.4b19.2 payload.
- `fw1405/index.html` — self-contained browser entry page.
- `fw1405/main.js`, `body.html`, `log-ui.js`, and `style.css` — source-package
  companion files retained in the route directory.

The source code and payload are present in the archive and statically linked
through local relative paths. This confirms packaging, not successful execution
on a physical PS4 14.05 console. No hardware test was performed as part of this
integration.

## PS5

The upstream PS5 chain expects `src/ps5/elfldr.elf` and `src/ps5/kexp.bin`.
These are not included; this package is configured as a PS4 host.

## Important

The firmware selector routes to the relevant host; it does not prove that a
payload is compatible with every firmware or console. The bundled Afterglow
README records reported hardware tests, but these are not a guarantee for this
repackaged ZIP. Save data before testing. Exploit attempts can crash or freeze
a console.

## Licensing

Payloads are third-party software and retain their original licenses. See
`THIRD_PARTY.md`, `afterglow/README.md`, and the upstream GoldHEN project.
