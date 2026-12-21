# Connecting sensors

Identify the sensor type, set the channel's RES jumper, then connect the sensor to the channel header.

| Sensor type | Examples | RES jumper | Header pins used | Conversion |
|---|---|---|---|---|
| Voltage-output sensor (3 wires) | Analogue sensor modules, TMP36, capacitive soil probes, joysticks, Hall sensors | Open (default) | GND, VDD, SIG | Vin = Vadc |
| Potentiometer | Rotary and slide potentiometers | Open (default) | GND and VDD to the ends, SIG to the wiper | % = Vadc / VDD × 100 |
| Bare resistive sensor (2 wires) | 10 kΩ NTC thermistor, LDR, force-sensitive resistor, flex sensor | Closed | GND, SIG | Rs = 10 kΩ × Vadc / (VDD − Vadc) |
| 5 V sensor | MQ gas modules, 0.5–4.5 V pressure transducers | Open (default) | GND, SIG | Vin = Vadc |

Disconnect power before connecting a sensor or changing a jumper.

## Voltage-output sensors

1. Confirm that the sensor operates from 3.3 V.
2. Leave the channel's RES jumper open.
3. Connect the sensor's ground, supply and signal wires to GND, VDD and SIG.

## Resistive sensors

1. Close the channel's RES jumper: JP5 for CH0, JP6 for CH1, JP7 for CH2 or JP8 for CH3. See [Solder jumpers](configuration.md#solder-jumpers).
2. Connect one sensor lead to SIG and the other to GND. Polarity does not matter.

Use a sensor with a resistance of 1–100 kΩ over the measurement range. Resolution is highest near 10 kΩ.

## 5 V sensors

1. Confirm that the sensor's output does not exceed VDD + 0.3 V (3.6 V on a 3.3 V board). If it does, fit a resistor divider between the sensor output and SIG.
2. Leave the channel's RES jumper open.
3. Power the sensor from a separate 5 V supply, such as the Raspberry Pi's 5 V pin.
4. Connect the sensor's ground to GND and its output, or the divider's output, to SIG.

!!! danger "Never connect a 5 V sensor's supply to the header's VDD pin"
    This places 5 V on the host's 3.3 V supply and can damage the host.

## Cables

- **Up to 3 m:** Standard cable.
- **Longer than 3 m:** Twisted or shielded cable.

Route sensor cables away from mains and motor wiring.

## Unsupported sensors

- Industrial 0–10 V and 4–20 mA signals.
- Thermocouples, RTDs (PT100, PT1000) and load cells. These require a dedicated amplifier board.
- Digital sensors (DHT22, DS18B20, I²C sensors). Connect these directly to the host.
