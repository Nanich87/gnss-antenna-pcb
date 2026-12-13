# GNSS Antenna PCB: Bluetooth bridge for the Raspberry Pi Pico (MicroPython).
#
# Forwards everything the u-blox ZED-F9P sends (NMEA, UBX) to the HC-05,
# and everything that arrives over Bluetooth (RTCM corrections, UBX
# commands) back to the receiver.
#
#   ZED-F9P  <-- UART0, GP16 (TX) / GP17 (RX) -->  Pico
#   HC-05    <-- UART1, GP4 (TX) / GP5 (RX)   -->  Pico

from machine import Pin, UART
import time

# The receiver's UART1 speed. The ZED-F9P ships at 38400; set it in u-center
# and save the configuration to the receiver.
GNSS_BAUD_RATE = 115200

# The HC-05 speed. It ships at 9600, which is too slow for RTK; change it
# once with hc05_setup.py.
BLUETOOTH_BAUD_RATE = 115200

UART_BUFFER_SIZE = 4096
CHUNK_SIZE = 512
LED_HOLD_MS = 50

gnss = UART(0, baudrate=GNSS_BAUD_RATE, tx=Pin(16), rx=Pin(17),
            rxbuf=UART_BUFFER_SIZE, txbuf=UART_BUFFER_SIZE)
bluetooth = UART(1, baudrate=BLUETOOTH_BAUD_RATE, tx=Pin(4), rx=Pin(5),
                 rxbuf=UART_BUFFER_SIZE, txbuf=UART_BUFFER_SIZE)

# The on-board LED blinks while data is flowing.
led = Pin("LED", Pin.OUT)

buffer = bytearray(CHUNK_SIZE)
view = memoryview(buffer)


def forward(source, target):
    """Copy the bytes waiting in source to target. Returns how many."""
    waiting = source.any()
    if waiting == 0:
        return 0

    count = source.readinto(buffer, min(waiting, CHUNK_SIZE))
    if not count:
        return 0

    target.write(view[:count])
    return count


def main():
    last_activity = time.ticks_ms()

    while True:
        moved = forward(gnss, bluetooth)
        moved += forward(bluetooth, gnss)

        now = time.ticks_ms()
        if moved:
            last_activity = now
            led.on()
        elif time.ticks_diff(now, last_activity) > LED_HOLD_MS:
            led.off()
            time.sleep_ms(1)


main()
