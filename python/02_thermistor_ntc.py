#!/usr/bin/env python3
"""Example 2: temperature from a 10 kΩ NTC thermistor.

**Board setup**

1. Close RES jumper JP5 (CH0).
2. Connect one thermistor lead to SIG (pin 3) of J2 and the other to GND (pin 1).
   Polarity does not matter.

**Script settings**

- Set `R0`, `T0_C` and `BETA` from the thermistor's datasheet.
- Measure VDD between TP5 and TP6 and set `VDD`. Alternatively, connect a spare header's
  VDD pin to its SIG pin with a jumper wire (RES open) and set `VDD_CHANNEL` to that channel.

Add `--mock` to run without hardware.
"""
import sys
import time

from pingoblin_ads1115 import (ADS1115, BusError, InputRangeError, MockBus, apply_calibration,
                               load_calibration, ntc_celsius, resistance_from_voltage)

NTC_CHANNEL = 0        # CH0 = J2, RES jumper JP5 closed
VDD = 3.30             # measured supply voltage (TP5 to TP6)
VDD_CHANNEL = None     # for example 3, to measure VDD on CH3 (J5 VDD connected to SIG)

# Thermistor datasheet values
R0 = 10_000.0          # resistance at T0
T0_C = 25.0
BETA = 3950.0          # datasheet value, commonly 3380, 3435 or 3950

R_OPEN = 5_000_000     # above this resistance (ohms), the thermistor is reported as disconnected

bus = MockBus() if "--mock" in sys.argv else 1   # --mock: simulated board
adc = ADS1115(bus, fsr=4.096)
cal = load_calibration()

try:
    while True:
        try:
            vdd = VDD
            if VDD_CHANNEL is not None:
                vdd = apply_calibration(adc.read_voltage(VDD_CHANNEL, samples=8), VDD_CHANNEL, cal)
            v = apply_calibration(adc.read_voltage(NTC_CHANNEL, samples=16), NTC_CHANNEL, cal)
        except InputRangeError as exc:
            print(exc)
        else:
            r = resistance_from_voltage(v, vdd)
            if r > R_OPEN:
                print("Open circuit: Check the thermistor is connected and the RES jumper is closed")
            elif r < 50:
                print(f"CH{NTC_CHANNEL} reads 0 V: Close the RES jumper JP{5 + NTC_CHANNEL} for a bare "
                      "thermistor, or check that the thermistor is not shorted")
            else:
                t = ntc_celsius(r, R0, T0_C, BETA)
                print(f"V={v:.4f} V  VDD={vdd:.3f} V  R={r/1000:7.3f} k  T={t:6.2f} C")
        time.sleep(1)
except BusError as exc:
    raise SystemExit(exc)
except KeyboardInterrupt:
    pass
