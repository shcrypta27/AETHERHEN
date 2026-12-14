# Payloads

## PS4 12.00 - 14.02

The vendored Afterglow engine includes firmware-specific kernel patch sets for:

- `afterglow/patchset-1200.bin` - 12.00
- `afterglow/patchset-1202.bin` - 12.02
- `afterglow/patchset-1250.bin` - 12.50
- `afterglow/patchset-1252.bin` - 12.52
- `afterglow/patchset-1300.bin` - 13.00
- `afterglow/patchset-1302.bin` - 13.02
- `afterglow/patchset-1304.bin` - 13.04
- `afterglow/patchset-1350.bin` - 13.50
- `afterglow/patchset-1352.bin` - 13.52
- `afterglow/patchset-1400.bin` - 14.00
- `afterglow/patchset-1402.bin` - 14.02

Payloads:

- `afterglow/goldhen.bin` - GoldHEN, used by default in the combined route
- `afterglow/hen.bin` - ps4-hen, selectable on the Afterglow page

The engine selects its firmware tables from the actual PS4 browser firmware
and refuses to run when a matching table is absent. The landing-page choice
only selects the appropriate launcher route; it does not force a firmware.

## PS4 9.00 - 11.52

The legacy Wobkot chain needs a raw payload at:

```
src/ps4/payload.bin
```

It is not bundled because the right payload depends on the firmware. Drop a
compatible payload there and reload the page. If the file is missing, the page
now stops before the kernel exploit and links back here.

Sources for a compatible payload include the GoldHEN releases and ps4-hen
builds for your firmware. Follow their own instructions and licenses.

## PS5

The upstream Wobkot PS5 chain expects:

```
src/ps5/elfldr.elf
src/ps5/kexp.bin
```

These are not bundled. The PS5 path is kept as upstream provided it; PS5
support depends on those files and the matching firmware offsets.

## Licensing

Payloads are third-party software. GoldHEN, ps4-hen and any payload you add
keep their own licenses; see `THIRD_PARTY.md`.
