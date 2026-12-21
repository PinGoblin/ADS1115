# ESP32 / MicroPython

Full documentation, including the API reference: https://pingoblin.github.io/ADS1115/

1. Copy `ads1115.py` to the MicroPython board with Thonny or `mpremote cp ads1115.py :`.
2. Copy `main.py` to run it at every start-up, or run a script once with `mpremote run <script>`.

| File | Function |
|---|---|
| `ads1115.py` | PinGoblin ADS1115 module. No dependencies |
| `main.py` | Reads a thermistor on CH0 (RES jumper closed) and voltages on CH1–CH3 |
| `ready_pin_fast.py` | Samples CH0 at the 860 samples/s data rate with an RDY interrupt. Requires J1 pin 5 connected to GPIO4 |

Default ESP32 wiring: SCL to GPIO22, SDA to GPIO21, VDD to 3V3 and GND to GND. Use a 100 kHz I²C clock. For 400 kHz, fit 2.2–4.7 kΩ resistors from SDA and SCL to 3.3 V.

To run without hardware, use the MicroPython Unix port on a computer: `micropython main.py --mock`.

```python
from machine import I2C, Pin
from ads1115 import ADS1115

i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=100_000)
adc = ADS1115(i2c, address=0x48, fsr=4.096, rate=128)
print(adc.read_voltage(0))
```
