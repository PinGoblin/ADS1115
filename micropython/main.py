"""ESP32 MicroPython example: A thermistor on CH0 and voltages on CH1–CH3.

Prints the temperature and three voltages once per second. Copy `ads1115.py` and this
file to the ESP32, then reset it.

**Wiring** (ESP32 DevKit. For other hosts, change the pin numbers in the script)

| PinGoblin ADS1115 J1 | ESP32 |
|---|---|
| 1 GND (Required) | GND |
| 2 VDD (Required) | 3V3 |
| 3 SCL (Required) | GPIO22 |
| 4 SDA (Required) | GPIO21 |

**Board setup**

- CH0 (J2): 10 kΩ NTC thermistor on the SIG and GND pins, RES jumper JP5 closed.
- CH1–CH3 (J3–J5): Voltage-output sensors, RES open.

To run without hardware, use the MicroPython Unix port on a computer:
`micropython main.py --mock`.
"""
import math
import sys
import time

from ads1115 import ADS1115, BusError, InputRangeError, MockI2C

VDD = 3.30            # measured supply voltage (TP5 to TP6)
R_EXC = 10_000        # on-board excitation resistor (ohms)
R0, T0_C, BETA = 10_000, 25.0, 3950   # thermistor datasheet values
R_OPEN = 5_000_000    # above this resistance (ohms), the thermistor is reported as disconnected

if "--mock" in sys.argv:
    i2c = MockI2C()   # simulated board
else:
    from machine import I2C, Pin
    # For 400 kHz, fit 2.2-4.7 kΩ resistors from SDA and SCL to 3.3 V
    i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=100_000)
found = i2c.scan()
print("I2C devices:", [hex(a) for a in found])
if 0x48 not in found:
    raise SystemExit("No board found at 0x48: Check the wiring and the address jumpers")

adc = ADS1115(i2c, address=0x48, fsr=4.096, rate=128)


def ntc_celsius(v):
    """Convert the CH0 voltage to °C (Beta equation), or `None` for an open or short circuit."""
    if v <= 0 or v >= VDD:
        return None
    r = R_EXC * v / (VDD - v)
    if r > R_OPEN:
        return None
    return 1 / (1 / (T0_C + 273.15) + math.log(r / R0) / BETA) - 273.15


def read(ch):
    """Read one channel in volts. Print the reason and return `None` if it is out of range."""
    try:
        return adc.read_voltage(ch, samples=4)
    except InputRangeError as exc:
        print(exc)
        return None


while True:
    try:
        v = [read(ch) for ch in range(4)]
    except BusError as exc:
        raise SystemExit(exc)
    if v[0] is not None and v[0] < 0.016:   # below 50 Ω: RES jumper open, or a shorted thermistor
        print("CH0 reads 0 V: Close the RES jumper JP5 for a bare thermistor, or check that the "
              "thermistor is not shorted")
    t = None if v[0] is None else ntc_celsius(v[0])
    t_txt = "--.-" if t is None else "%.2f" % t
    v_txt = ["over" if x is None else "%.3f" % x for x in v[1:]]
    print("T=%s C   CH1=%s V  CH2=%s V  CH3=%s V" % (t_txt, v_txt[0], v_txt[1], v_txt[2]))
    time.sleep(1)
