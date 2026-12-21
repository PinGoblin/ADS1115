# Configuration

Solder jumpers set the I²C address, each channel's sensor mode and the I²C pull-up resistors. Software sets the full-scale range and the data rate.

## Solder jumpers

Disconnect power before changing a jumper.

- **To close a jumper:** Heat both pads with a soldering iron and apply solder to bridge them.
- **To open a soldered jumper:** Remove the solder with solder wick.
- **To open JP1 or JP9 (closed at the factory):** Cut the copper trace between the pads with a craft knife. Confirm with a multimeter that the pads are no longer connected. To close the jumper again, bridge the pads with solder.

### RES jumpers (JP5–JP8)

| Sensor | RES jumper |
|---|---|
| Voltage-output sensor or potentiometer | Open (default) |
| Bare resistive sensor | Closed |

JP5, JP6, JP7 and JP8 set CH0, CH1, CH2 and CH3. See [Connecting sensors](connecting-sensors.md) for wiring.

### I²C address jumpers (JP1–JP4)

Close one address jumper only.

| Address | JP1 | JP2 | JP3 | JP4 |
|---|---|---|---|---|
| 0x48 (default) | ✓ Closed | ✗ Open | ✗ Open | ✗ Open |
| 0x49 | ✗ Cut | ✓ Closed | ✗ Open | ✗ Open |
| 0x4A | ✗ Cut | ✗ Open | ✓ Closed | ✗ Open |
| 0x4B | ✗ Cut | ✗ Open | ✗ Open | ✓ Closed |

For 0x4A and 0x4B, JP1 must be fully cut. If it is not, no device on the I²C bus responds.

### Pull-up jumper (JP9)

JP9 connects the board's 10 kΩ pull-up resistors to SDA and SCL. RDY is not affected.

| Host | JP9 |
|---|---|
| Raspberry Pi | Closed (default). Cut only if more than four devices with 10 kΩ pull-ups share the bus |
| ESP32, Raspberry Pi Pico | Closed (default). Cut only if other pull-up resistors are fitted to SDA and SCL |

## Multiple boards on one bus

1. Set a different address on each board, in this order: 0x48, 0x49, 0x4B, 0x4A.
2. Connect J1 pins 1–4 (GND, VDD, SCL, SDA) of all boards in parallel.
3. If RDY is used, connect J1 pin 5 of each board to a separate GPIO.
4. Run [`04_multiple_boards.py`](../api/examples-python.md#04_multiple_boardspy) to confirm that all boards respond.

| Host | Maximum boards | I²C clock |
|---|---|---|
| Raspberry Pi | 4. If more than four devices on the bus have 10 kΩ pull-ups, cut JP9 on the additional boards | 100 kHz or 400 kHz |
| ESP32, Raspberry Pi Pico | 4 | 100 kHz. For 400 kHz, fit 2.2–4.7 kΩ resistors from SDA and SCL to 3.3 V at the host |

## Full-scale range

Set the range with the `fsr` argument of `ADS1115`, or change `adc.fsr` between readings. Select the smallest range that exceeds the highest expected voltage.

| `fsr` | Full-scale range | Resolution (1 count) | Application |
|---|---|---|---|
| 6.144 | ±6.144 V | 187.5 µV | Boards powered from 5 V |
| 4.096 (default) | ±4.096 V | 125 µV | Boards powered from 3.3 V |
| 2.048 | ±2.048 V | 62.5 µV | Signals below 2 V |
| 1.024 | ±1.024 V | 31.3 µV | Signals below 1 V |
| 0.512 | ±0.512 V | 15.6 µV | Signals below 0.5 V, differential pairs |
| 0.256 | ±0.256 V | 7.8 µV | Signals below 0.25 V, differential pairs |

The input voltage must not exceed VDD at any range setting.

A reading at the full-scale limit is not valid, and the libraries raise `InputRangeError`. On a board powered from 5 V, use `fsr=6.144`: At `fsr=4.096`, a resistive sensor above 45 kΩ (a 10 kΩ thermistor below −5 °C) exceeds the range.

## Data rate

Set the rate with the `rate` argument, or change `adc.rate` between readings. Lower rates reduce noise.

| `rate` (samples/s) | Application |
|---|---|
| 8 | Calibration and slow signals, such as temperature |
| 128 (default) | General use |
| 860 | Fast sampling |

The other settings are 16, 32, 64, 250 and 475.

## Differential inputs

Use `read_differential()` to measure the voltage between CH0–CH1, CH0–CH3, CH1–CH3 or CH2–CH3.

- Keep both inputs between GND and VDD.
- Leave the RES jumpers of both channels open.
