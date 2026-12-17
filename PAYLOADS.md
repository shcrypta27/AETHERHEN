# Payloads — AETHERHEN v1.2

## PS4 9.00–11.52 — Wobkot / Lapse

The legacy route includes `src/ps4/payload.bin`, copied byte-for-byte from
`afterglow/goldhen.bin` (GoldHEN v2.4b18.14).

- Size: 298,776 bytes
- SHA-256: `c5480587d99efc2e3cc132352d9b7cf052dd3068280f1686e7fbb37d57e9ba8b`
- Upstream: https://github.com/GoldHEN/GoldHEN

This is a shared GoldHEN payload, not a separately compiled file for every
firmware. The Wobkot/Lapse browser and kernel tables remain firmware-aware.
If a specific firmware rejects this payload, replace it with a build intended
for that firmware.

## PS4 12.00–14.02 — Afterglow

Firmware-specific patch sets are included:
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

Payloads:
- `afterglow/goldhen.bin` — GoldHEN v2.4b18.14
- `afterglow/hen.bin` — ps4-hen

## PS5

The upstream PS5 chain expects `src/ps5/elfldr.elf` and `src/ps5/kexp.bin`.
These are not included; this package is configured as a PS4 host.

## Important

The firmware selector routes to the relevant exploit engine; it does not
make a payload compatible with every firmware. Save data before testing.
Exploit attempts can crash or freeze a console.

## Licensing

Payloads are third-party software and retain their original licenses. See
`THIRD_PARTY.md`, `afterglow/README.md`, and the upstream GoldHEN project.
