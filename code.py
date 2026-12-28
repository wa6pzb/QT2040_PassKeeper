import time
import board
import digitalio
import neopixel
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS
from adafruit_hid.keycode import Keycode

# --- Setup Hardware ---
# On the Trinkey QT2040, the BOOT button is accessible as board.BUTTON
button = digitalio.DigitalInOut(board.BUTTON)
button.direction = digitalio.Direction.INPUT
button.pull = digitalio.Pull.UP

pixel = neopixel.NeoPixel(board.NEOPIXEL, 1, brightness=0.2)

kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUS(kbd)

# --- Credential Slots ---
# Format: ("Slot Name", (R, G, B), "Username\tPassword" or "Password")
SLOTS = [
    ("Primary Login", (0, 0, 255), "Correct-Horse-Battery-Staple"),     # Blue
    ("Admin Account", (255, 165, 0), "admin\tSuperSecretPass!2026"),    # Orange
    ("PIN Code",      (128, 0, 128), "849201"),                         # Purple
    ("Account 2",     (0, 255, 0), "Correct-Horse-Battery-Staple"),     # Green
]

current_slot = 0
LONG_PRESS_TIME = 0.8  # Seconds to hold before typing

def update_led(slot_index):
    pixel.fill(SLOTS[slot_index][1])

def type_credential(slot_index):
    # Flash green to confirm typing started
    pixel.fill((0, 255, 0))
    secret = SLOTS[slot_index][2]
    layout.write(secret)
    kbd.send(Keycode.ENTER)
    time.sleep(0.3)
    update_led(slot_index)

# Initialize LED to first slot
update_led(current_slot)

while True:
    # Button reads False when pressed (active-low)
    if not button.value:
        press_start = time.monotonic()
        typed = False

        # Wait while button is held down
        while not button.value:
            if not typed and (time.monotonic() - press_start) >= LONG_PRESS_TIME:
                type_credential(current_slot)
                typed = True
            time.sleep(0.01)

        # If released before LONG_PRESS_TIME, cycle to the next slot
        if not typed:
            current_slot = (current_slot + 1) % len(SLOTS)
            update_led(current_slot)

        # Simple debounce delay
        time.sleep(0.15)

