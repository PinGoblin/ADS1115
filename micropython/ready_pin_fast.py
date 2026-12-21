"""ESP32 MicroPython example: Fast sampling with the RDY pin.

Samples CH0 at the 860 samples/s data rate for 2 seconds and prints the statistics. RDY
triggers an interrupt when each conversion finishes.

I²C transfer time reduces the achieved sample rate. To increase it, fit 2.2–4.7 kΩ resistors
from SDA and SCL to 3.3 V and set `freq=400_000`.

**Extra wiring (Required):** PinGoblin ADS1115 J1 pin 5 (RDY) to ESP32 GPIO4.

Run with `mpremote run ready_pin_fast.py`. To run without hardware, use the MicroPython Unix
port on a computer: `micropython ready_pin_fast.py --mock`.
"""
import sys
import time

from ads1115 import ADS1115, BusError, InputRangeError, MockI2C

MOCK = "--mock" in sys.argv
if MOCK:
    i2c = MockI2C()   # simulated board
else:
    from machine import I2C, Pin
    i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=100_000)
adc = ADS1115(i2c, fsr=4.096, rate=860)

ready = False


def on_ready(pin):
    """Record that a conversion has finished."""
    global ready
    ready = True


def start():
    """Start the next conversion. A simulated board has no RDY signal, so set the flag directly."""
    adc.start(0)
    if MOCK:
        on_ready(None)


try:
    adc.enable_ready_pin()
    if not MOCK:
        rdy = Pin(4, Pin.IN, Pin.PULL_UP)
        rdy.irq(trigger=Pin.IRQ_FALLING, handler=on_ready)

    samples = []
    over = 0
    deadline = time.ticks_add(time.ticks_ms(), 2000)
    start()
    while time.ticks_diff(deadline, time.ticks_ms()) > 0:
        if ready:
            ready = False
            try:
                samples.append(adc.result_voltage())
            except InputRangeError:
                over += 1
            start()
except BusError as exc:
    raise SystemExit(exc)

if over:
    print("%d readings beyond the ±4.096 V range: Use a larger fsr" % over)
n = len(samples)
if n:
    mean = sum(samples) / n
    print("%d samples in 2 s (%.0f per s)" % (n, n / 2))
    print("mean %.4f V  min %.4f V  max %.4f V" % (mean, min(samples), max(samples)))
elif not over:
    print("No ready pulses: Check the RDY wire from J1 pin 5 to GPIO4")
