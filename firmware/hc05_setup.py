# One-time HC-05 setup: Bluetooth name and serial speed (MicroPython).
#
# 1. Power off the board.
# 2. Connect the KEY pad to the 3.3V pad with a wire.
# 3. Power on. The HC-05 starts in AT command mode (its LED blinks slowly).
# 4. Run this script: mpremote run firmware/hc05_setup.py
# 5. Power off, remove the wire, power on again.

from machine import Pin, UART
import time

# In AT command mode the HC-05 always talks at 38400 baud.
AT_BAUD_RATE = 38400

NAME = "GNSS-ZED-F9P"
NEW_BAUD_RATE = 115200   # must match BLUETOOTH_BAUD_RATE in main.py

uart = UART(1, baudrate=AT_BAUD_RATE, tx=Pin(4), rx=Pin(5))


def command(text):
    uart.read()  # drop anything left over
    uart.write(text + "\r\n")
    time.sleep_ms(500)
    reply = uart.read()
    if reply:
        reply = reply.decode("ascii", "replace").strip()
    else:
        reply = "(no reply)"
    print(text, "->", reply)
    return reply


if "OK" not in command("AT"):
    print("No reply from the HC-05. Is KEY connected to 3.3V at power-on?")
else:
    command("AT+VERSION?")
    command("AT+NAME=" + NAME)
    command("AT+UART=%d,0,0" % NEW_BAUD_RATE)
    command("AT+UART?")
    print("Done. Power off, remove the KEY wire and power on again.")
