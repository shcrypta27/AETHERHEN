<p align="center">
  <img src="assets/logo.png" alt="AETHERHEN Logo" width="220">
</p>

<h1 align="center">AETHERHEN v1.5.1</h1>

<p align="center">
  A browser-based host package for PlayStation 4 consoles supporting firmware versions <strong>9.00 through 14.05</strong>, featuring an automatic firmware router and a unified dark user interface.
</p>

<p align="center">
  <img src="https://shields.io" alt="Version">
  <img src="https://shields.io" alt="PS4 Firmware">
  <img src="https://shields.io" alt="License">
</p>

> **Disclaimer:** Run this software only on hardware you own. Because this process modifies system memory temporarily, a full reboot returns the console to its original state. Always close open applications and save your progress beforehand.

---

## Supported Firmware & Routing

The main hub automatically detects your console's system software and selects the appropriate execution path:

* **14.05.** Uses a dedicated experimental path located in the `fw1405` directory (currently untested on physical hardware).
* **14.04.** Uses a dedicated implementation built specifically for this firmware.
* **14.00 – 14.02.** Combines a fast browser primitive with a secondary stage for rapid execution (averaging roughly 3.7 to 4.5 seconds on retail 14.02 units).
* **12.00 – 13.52.** Routes directly to the standard engine.
* **9.00 – 11.52.** Uses the legacy browser path (requires manually placing a compatible binary file in the source directory).

---

## Quick Start (Local Host)

1. **Prepare the Console.** Close all running games and ensure the console has not already been modified during the current boot cycle.
2. **Start the Server.** Run the included Python script (`host.py`) or launch the Windows batch file (`start.cmd`). Note the local IP address displayed in the terminal.
3. **Open on Console.** Navigate to that local address using the console's web browser.
4. **Wait for Cache.** Keep your internet connection active until the offline storage indicator reaches 100%.
5. **Launch.** Select the start button once it becomes active. Your preferred payload selection is saved automatically in browser storage.

*Note: Always perform a cold reboot before attempting another run.*

---

## GitHub Pages Deployment

You can host this package statically on GitHub Pages:

1. Push the repository contents to your `main` branch (keep the `.nojekyll` file in the root folder).
2. Open your repository **Settings > Pages**, and set the source to deploy from the `main` branch root.
3. Access your live site via `https://<username>.github.io/<repository>/`.
4. Do not upload local self-signed certificates (`localhost.pem`) to public repositories.

---

## Key Features & Architecture

* **Pre-Execution Validation.** Verifies memory addresses and gadget bytes before making system-level calls, preventing unnecessary crashes if an offset mismatches.
* **Adaptive Memory Management.** Uses vectorized memory filling and self-adjusting buffer sizes (defaulting to 3 MiB) to minimize out-of-memory browser prompts.
* **Built-in Diagnostics.** Includes standalone pages for testing browser primitives (`primitive-test.html`) and verifying server MIME types (`diag.html`).
* **Maintenance Scripts.** Includes Python utilities in the `tools` folder for static checks, manifest generation, and upstream engine updates.

---

## Common Issues

* **Out of Memory Prompt.** Press **OK**; the page will automatically reload and retry using smaller memory buffers.
* **Already Active Warning.** The system detected an active session from an earlier run. Restart the console completely before trying again.
* **Stuck or Unfrozen Handles.** If the log warns that handles were not cleared, do not exit the browser. Hold the power button to force a full shutdown.
* **Connection Refused.** Ensure both devices share the same local network and that Python is permitted through your firewall.

---

## Credits & Licensing

This project incorporates work from several open-source contributors:

* **Wobkot** (`ufm42`) — MIT License
* **Afterglow** (`well0nez`) — AGPL-3.0 License
* **Payloads** (`GoldHEN` by SiSTRo & `ps4-hen`) — Subject to their respective third-party terms

Because AGPL-3.0 components are bundled, the combined distribution is governed by the **AGPL-3.0** license. Check `THIRD_PARTY.md` for full details.
