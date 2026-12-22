# Payloads — AETHERHEN v1.4.2

## PS4 9.00–11.52 — Wobkot / Lapse

The legacy route expects a raw payload at `src/ps4/payload.bin`.

**That file is not included in this ZIP.** The documentation in older
revisions described a GoldHEN payload at this path, but the actual archive
does not contain it. Consequently, the legacy route is incomplete until a
valid payload is supplied separately. Do not create an empty or dummy file.
Confirm the payload's source, integrity and compatibility before use.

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
