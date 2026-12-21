# Accuracy and calibration

Voltage readings are accurate to ±0.3 % without calibration. One-point calibration reduces this error. For resistive sensors, use the measured VDD.

| Error source | Error | Correction |
|---|---|---|
| Input loading | 0.1 % low at ±4.096 V, 0.7 % low at ±0.256 V | One-point calibration |
| ADC gain and offset | 0.01 % typical, 0.15 % maximum | One-point calibration |
| VDD value (resistive sensors only) | 0.3–0.5 °C per 1 % of VDD error, for a 10 kΩ NTC at room temperature | Measure VDD between TP5 and TP6, or on a spare channel |
| Excitation resistor tolerance (resistive sensors only) | 0.25 °C for a 10 kΩ NTC | Temperature calibration |
| Thermistor tolerance and Beta value | ±0.2 °C to ±1 °C, depending on the thermistor | Use the datasheet Beta value or a Steinhart–Hart fit |
| Noise | 1–3 counts at 128 samples/s | Average several readings or reduce the data rate |

## One-point voltage calibration

1. Leave the channel's RES jumper open.
2. Connect the channel header's VDD pin to its SIG pin with a jumper wire.
3. Measure the voltage between SIG and GND at the header with a multimeter.
4. Run `python3 06_calibrate.py <channel> <volts>`, for example `python3 06_calibrate.py 0 3.297`.
5. Repeat for each channel in use.

The factors are saved to `calibration.json`. Examples 01, 02 and 05 apply them automatically.

## Continuous VDD measurement

1. Select a spare channel and leave its RES jumper open.
2. Connect the channel header's VDD pin to its SIG pin with a jumper wire.
3. Set `VDD_CHANNEL` in `02_thermistor_ntc.py` to the channel number.

The script then uses the measured VDD for every temperature reading.

## Temperature calibration

1. Place the thermistor beside a reference thermometer, at a temperature near the middle of the measurement range.
2. Allow both readings to stabilise.
3. Adjust `R0` or `BETA` in the script until the readings agree.
