import board
import digitalio
import storage
import usb_cdc

# Set up the onboard BOOT button (active-low)
button = digitalio.DigitalInOut(board.BUTTON)
button.direction = digitalio.Direction.INPUT
button.pull = digitalio.Pull.UP

# button.value is True when NOT pressed, False when held down
if button.value:
    # Hide the CIRCUITPY flash drive
    storage.disable_usb_drive()
    # Optional: Also disable the serial REPL console so it only appears as a keyboard
    usb_cdc.disable()
else:
    # Button is held during plug-in: enable drive and serial console for editing
    storage.enable_usb_drive()
    usb_cdc.enable()

# Release the pin so code.py can re-initialize and use board.BUTTON
button.deinit()
