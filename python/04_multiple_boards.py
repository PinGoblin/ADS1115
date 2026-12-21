#!/usr/bin/env python3
"""Example 4: several boards on one I²C bus, up to 16 channels.

Finds every board at 0x48–0x4B and prints all channels once per second.

**Board setup**

1. Set a different address on each board with the solder jumpers:

    | Board | Jumpers | Address |
    |---|---|---|
    | 1 | JP1 closed (default) | 0x48 |
    | 2 | Cut JP1, close JP2 | 0x49 |
    | 3 | Cut JP1, close JP4 | 0x4B |
    | 4 | Cut JP1, close JP3 | 0x4A |

2. Connect J1 pins 1–4 (GND, VDD, SCL, SDA) of all boards in parallel to the Raspberry Pi.
3. Run `i2cdetect -y 1` and confirm that every address appears.

Add `--mock` to run without hardware.
"""
import sys
import time

from pingoblin_ads1115 import BusError, InputRangeError, MockBus, find_boards

# --mock: two simulated boards, at 0x48 and 0x49
bus = MockBus(addresses=(0x48, 0x49)) if "--mock" in sys.argv else 1
boards = find_boards(bus, fsr=4.096)     # tries 0x48-0x4B
for addr in boards:
    print(f"Found board at 0x{addr:02X}")

if not boards:
    raise SystemExit("No boards found: Check the wiring, the power and `i2cdetect -y 1`")


def read(adc, ch):
    """Read one channel as text, or return "over" if it is out of range."""
    try:
        return f"{adc.read_voltage(ch):5.3f}"
    except InputRangeError:
        return " over"


try:
    while True:
        line = []
        for addr, adc in boards.items():
            volts = " ".join(read(adc, ch) for ch in range(4))
            line.append(f"0x{addr:02X}: {volts}")
        print("  |  ".join(line))
        time.sleep(1)
except BusError as exc:
    raise SystemExit(exc)
except KeyboardInterrupt:
    pass
