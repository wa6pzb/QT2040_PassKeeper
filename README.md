# RP2040 USB HID Password Keeper (CircuitPython)

A DIY hardware password dongle built with **CircuitPython** for the **Adafruit Trinkey QT2040** (or compatible RP2040 boards). It emulates a standard USB HID keyboard to type stored credentials at the press of a button, using an onboard RGB NeoPixel to indicate credential slots and a stealth `boot.py` script to hide the USB flash drive during normal use.

---

## Features
* **Multi-Slot Credential Storage:** Cycle through multiple credential slots using a single button.
* **Visual Slot Indicator:** Each slot is assigned a distinct NeoPixel color for quick identification.
* **Plug-and-Play USB HID:** Enumerates as a standard USB keyboard—no drivers or host software required.
* **Stealth Mode (`boot.py`):** Automatically disables the `CIRCUITPY` USB mass-storage drive and serial console during normal operation so passwords cannot be read from the filesystem.
* **Timed Unlock Window:** Includes a 1.5-second white LED window upon plug-in to safely enter maintenance/editing mode without accidentally triggering the `RPI-RP2` hardware bootloader.

---

## Hardware & Software Requirements
* **Board:** Adafruit Trinkey QT2040 (or any RP2040 board with a button and NeoPixel)
* **Firmware:** [CircuitPython](https://circuitpython.org) (8.x or 9.x)
* **Libraries:** From the [Adafruit CircuitPython Library Bundle](https://circuitpython.org), copy the following into `/CIRCUITPY/lib/`:
  * `adafruit_hid/` (folder)
  * `neopixel.mpy`

---

## Project Structure
```text
CIRCUITPY/
├── boot.py          # Stealth mode logic (hides USB drive unless unlocked at boot)
├── code.py          # Main HID keyboard and slot-selection logic
└── lib/
    ├── adafruit_hid/
    └── neopixel.mpy
```

---

## Installation & Setup

1. **Install CircuitPython:** Flash the latest CircuitPython `.uf2` firmware onto your Trinkey QT2040.
2. **Add Libraries:** Copy `adafruit_hid/` and `neopixel.mpy` into the `lib/` folder on the `CIRCUITPY` drive.
3. **Configure Credentials (`code.py`):** Edit the `SLOTS` list in `code.py` with your desired labels, RGB colors, and keystroke strings (use `\t` to tab between username and password fields):
   ```python
   SLOTS = [
       ("Primary Login", (0, 0, 255), "Correct-Horse-Battery-Staple"),     # Blue
       ("Admin Account", (255, 165, 0), "admin\tSuperSecretPass!2026"),    # Orange
       ("PIN Code",      (128, 0, 128), "849201"),                          # Purple
   ]
   ```
4. **Enable Stealth Mode (`boot.py`):** Save `boot.py` to the root of `CIRCUITPY`. Once saved, eject and re-plug the board to activate stealth mode.

---

## Usage

### Normal Operation (Typing Passwords)
1. **Plug in** the Trinkey without pressing any buttons.
2. The NeoPixel will flash **white** for 1.5 seconds (boot unlock window), then settle on the color of **Slot 1**.
3. **Short Press (`BOOT` button):** Cycles to the next credential slot, updating the NeoPixel color.
4. **Long Press (Hold `BOOT` for 0.8s):** Flashes **green**, types the active slot's credential string, and sends `Enter`.

### Maintenance Mode (Editing `code.py` or `boot.py`)
Because holding `BOOT` *before* plugging in triggers the RP2040's hardware `RPI-RP2` bootloader, use the timed unlock window instead:
1. **Plug in** the Trinkey first without touching the button.
2. While the NeoPixel is glowing **white** (within 1.5 seconds of plug-in), **press and hold `BOOT`**.
3. The LED will flash **blue** to confirm maintenance mode, and the `CIRCUITPY` drive will mount on your computer.

---

## Troubleshooting & Recovery
* **`RPI-RP2` drive appears instead of `CIRCUITPY`:** You held the `BOOT` button before applying power. Unplug the device, plug it in first, and press `BOOT` only after the white LED turns on.
* **Locked out of `CIRCUITPY`:** Plug the device in and tap `BOOT` right as the status LED flashes yellow during startup to enter **CircuitPython Safe Mode**, which bypasses `boot.py` and mounts the drive.

---

## Security Disclaimer
The RP2040 microcontroller does not feature hardware-encrypted flash storage. While `boot.py` hides the `CIRCUITPY` drive from casual inspection over USB, physical access to the flash chip or entering Safe Mode can expose `code.py` in plain text. For higher security, consider adding a button-sequence PIN lock in `code.py` or pairing the board with a hardware crypto co-processor (such as the Adafruit ATECC608) over STEMMA QT.
