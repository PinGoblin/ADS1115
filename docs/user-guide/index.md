# User guide

The PinGoblin ADS1115 adds four 16-bit analogue inputs to a Raspberry Pi, ESP32 or other I²C host. This guide covers the hardware. See the [API](../api/index.md) section for the Raspberry Pi and MicroPython libraries.

## Key features

- **Four analogue inputs**: 4 single-ended or 2 differential channels, up to 860 samples/s
- **One 3-pin header per channel**: GND, VDD and SIG
- **Resistive sensor support**: One solder jumper per channel, no external components
- **Input protection**: Withstands brief faults of up to ±15 V on each SIG pin
- **Four I²C addresses**: Up to four boards (16 channels) on one bus
- **Low idle current**: 5 µA maximum
- **Four M2.5 mounting holes**

## Summary specifications

| Specification | Value |
|---|---|
| ADC | Texas Instruments ADS1115, 16-bit |
| Channels | 4 single-ended or 2 differential |
| Sample rate | 8–860 samples/s (programmable) |
| Full-scale ranges | ±6.144 V, ±4.096 V, ±2.048 V, ±1.024 V, ±0.512 V, ±0.256 V |
| Supply voltage (VDD) | 2.7–5.25 V. Use 3.3 V with a Raspberry Pi or ESP32 |
| Supply current, board only | 5 µA maximum idle, 300 µA maximum while converting |
| Sensor supply (VDD on J2–J5) | 500 mA maximum, all headers combined |
| Input voltage range | 0 V to VDD |
| Interface | I²C, address 0x48 (default), 0x49, 0x4A or 0x4B |

See [Electrical specifications and safety](specifications.md) for all limits.
