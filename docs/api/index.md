# PinGoblin ADS1115 API

Two libraries with a common interface read the PinGoblin ADS1115: One for the Raspberry Pi and one for MicroPython boards. Both include example scripts.

| Folder | Runs on | Contents | Dependencies |
|---|---|---|---|
| [`python/`](https://github.com/PinGoblin/ADS1115/tree/main/python) | Raspberry Pi and other Linux boards | [`pingoblin_ads1115`](reference/pingoblin_ads1115.md) package and [six example scripts](examples-python.md) | [`smbus2`](https://pypi.org/project/smbus2/), installed automatically |
| [`micropython/`](https://github.com/PinGoblin/ADS1115/tree/main/micropython) | ESP32, Raspberry Pi Pico and other MicroPython boards | [`ads1115`](reference/ads1115.md) module and [two example scripts](examples-micropython.md) | None |

## Raspberry Pi quick start

1. Run `sudo raspi-config`, select Interface Options → I2C → Enable, then reboot.
2. Confirm that the board responds, then install the library:

```bash
i2cdetect -y 1           # default address: 48
python3 -m venv ~/ads-env && source ~/ads-env/bin/activate
pip install "git+https://github.com/PinGoblin/ADS1115#subdirectory=python"
```

Read a thermistor on CH0 with JP5 (RES) closed:

```python
from pingoblin_ads1115 import ADS1115, resistance_from_voltage, ntc_celsius

adc = ADS1115(address=0x48)                 # I²C bus 1, ±4.096 V, 128 samples/s
v = adc.read_voltage(0, samples=16)         # CH0 (J2), volts
print(ntc_celsius(resistance_from_voltage(v, vdd=3.30)))   # °C
```

To run the examples, copy the [`python`](https://github.com/PinGoblin/ADS1115/tree/main/python) folder to the Raspberry Pi and run `python3 01_read_all_channels.py` in that folder.

The Raspberry Pi library is thread-safe, so several threads can share one board. The [PinGoblin DRV8874](https://pingoblin.github.io/DRV8874/) motor driver library uses it to read motor current.

## MicroPython quick start

Install the module with `mpremote mip install github:PinGoblin/ADS1115/micropython`, or copy `ads1115.py` to the MicroPython board with Thonny. Then read all four channels:

```python
from machine import I2C, Pin
from ads1115 import ADS1115

i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=100_000)   # ESP32 defaults
adc = ADS1115(i2c, address=0x48, fsr=4.096, rate=128)
print([adc.read_voltage(ch) for ch in range(4)])
```

## Running without hardware

Add `--mock` to run any example on a simulated board, for example `python3 02_thermistor_ntc.py --mock`. Use `MockBus` to simulate a board in other programs:

```python
from pingoblin_ads1115 import ADS1115, MockBus

bus = MockBus()                     # one simulated board at 0x48
bus.volts[0x48][0] = 1.2            # CH0 now reads 1.2 V
adc = ADS1115(bus)
print(adc.read_voltage(0))
```

On MicroPython, use `MockI2C` in place of `machine.I2C`. To run the MicroPython examples on a computer, use the MicroPython Unix port: `micropython main.py --mock`.

## Errors

Both libraries raise the same exceptions. Each message states the cause and the corrective action.

| Exception | Raised when | Example message |
|---|---|---|
| `BusError` (an `OSError`) | The board does not answer on the I²C bus | `No answer from the board at 0x48 ([Errno 121] Remote I/O error): Check the J1 wiring, the power and the address jumpers` |
| `InputRangeError` (a `ValueError`) | A reading reaches the full-scale range, so its value is not valid | `CH0 is at the ±4.096 V full-scale limit, so the reading is not valid: Use a larger range, for example ADS1115(fsr=6.144) on a board powered from 5 V` |
| `ValueError` | The address, range, rate, channel or differential pair is not valid | `channel must be 0-3 (CH0 is J2, CH3 is J5)` |

After the cause is corrected, the next reading succeeds without a reset. `read_raw()` returns the full-scale count (32767) instead of raising `InputRangeError`.

```python
from pingoblin_ads1115 import ADS1115, BusError, InputRangeError

adc = ADS1115()
try:
    print(adc.read_voltage(0))
except InputRangeError as exc:
    print(exc)                      # states the range to use
except BusError as exc:
    print(exc)                      # states what to check
```

## Differences between the Raspberry Pi and MicroPython libraries

| | Raspberry Pi (`pingoblin_ads1115`) | MicroPython (`ads1115`) |
|---|---|---|
| First argument | `bus`: Bus number (default 1), or an open bus object | `i2c`: A `machine.I2C` or `SoftI2C` object |
| Simulated board | `MockBus` | `MockI2C` |
| Shared between threads | ✓ | ✗ Use from one thread or task only |
| Context manager (`with ADS1115() as adc:`) | ✓ | ✗ |
| `find_boards()` | ✓ | ✗ Use `i2c.scan()` |
| Conversion maths and calibration (`resistance_from_voltage()`, `ntc_celsius()` and others) | ✓ | ✗ Use the [conversion formulas](#conversion-formulas) |

The remaining interface is identical: `read_raw()`, `read_voltage()`, `read_differential()`, `enable_ready_pin()`, `start()`, `result_voltage()`, the `address`, `fsr` and `rate` arguments, `ADDRESSES`, `BusError` and `InputRangeError`.

## Choosing settings

| Setting | Argument | Recommended |
|---|---|---|
| I²C address | `address=0x48` | Match the board's address jumper |
| Full-scale range | `fsr=4.096` | ±4.096 V on a 3.3 V board, ±6.144 V on a 5 V board |
| Samples per second | `rate=128` | 128 for general use, 8 for calibration and slow signals |
| I²C bus (Raspberry Pi only) | `bus=1` | 1 (the bus on the 40-pin header) |

See [Configuration](../user-guide/configuration.md) and [Accuracy and calibration](../user-guide/accuracy.md) for details.

## Conversion formulas

Vadc is the voltage the ADC reports.

**Resistive sensor resistance** (RES jumper closed), calculated by [`resistance_from_voltage()`][pingoblin_ads1115.resistance_from_voltage]:

```text
Rs = 10 kΩ × Vadc / (VDD − Vadc)
```

**NTC thermistor temperature** in kelvin (Beta equation), calculated by [`ntc_celsius()`][pingoblin_ads1115.ntc_celsius]:

```text
1/T = 1/T0 + ln(Rs / R0) / B
```

Take R0, T0 and B from the thermistor's datasheet. Typical values are 10 kΩ, 298.15 K and 3950. Subtract 273.15 to convert kelvin to degrees Celsius.

**Voltage-output sensors:** Apply the formula in the sensor's datasheet to Vadc.
