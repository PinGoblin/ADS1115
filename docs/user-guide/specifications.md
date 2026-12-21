# Electrical specifications and safety

Supply the PinGoblin ADS1115 with 2.7–5.25 V, and keep every input between 0 V and VDD.

## Safety rules

- **Never connect the board to mains voltage or to circuits referenced to mains.**
- **Never power the board from 5 V when it is wired to a Raspberry Pi or ESP32.** The I²C pins of these hosts are rated for 3.3 V only.
- **Never swap VDD and GND.** Reversed polarity destroys the board.
- **Never connect a supply to VDD on a sensor header (J2–J5).** This pin is a supply output.
- **Never draw more than 500 mA from the sensor headers, or short a header's VDD to GND.** The sensor supply has no fuse. A short or an overload resets the host.
- **Never put more than 5.5 V on VDD, or more than ±15 V on a SIG pin.**
- **Disconnect power before connecting or disconnecting J1.**
- **Disconnect power before closing or cutting solder jumpers.**
- **Handle the board by its edges.** Static discharge can damage it.

## Which host pin to use

VDD must equal the host's I²C voltage.

| Host | Connect J1 pin 2 (VDD) to | Never connect it to |
|---|---|---|
| Raspberry Pi (all 40-pin models) | Pin 1 or pin 17 (3V3) | Pin 2 or pin 4 (5V) |
| ESP32 DevKit | 3V3 | 5V or VIN |
| Raspberry Pi Pico | Pin 36 (3V3 OUT) | Pin 39 (VSYS) or pin 40 (VBUS) |

## Current budget

Add the loads that apply. The total must not exceed the rating of the host's 3.3 V pin.

| Load | Maximum current at 3.3 V |
|---|---|
| Board, idle | 5 µA |
| Board, while converting | 300 µA |
| Each channel with its RES jumper closed | 0.33 mA |
| SDA, SCL and RDY, each while low | 0.33 mA |
| Sensors powered from J2–J5 | Sum of the sensors' supply currents, 500 mA maximum for all headers combined |

## Operating conditions

| Parameter | Min | Typical | Max | Unit |
|---|---|---|---|---|
| Supply voltage, VDD | 2.7 | 3.3 | 5.25 | V |
| Supply current, board only, idle | — | 0.5 | 5 | µA |
| Supply current, board only, while converting | — | 150 | 300 | µA |
| Sensor supply current, VDD on J2–J5, all headers combined | — | — | 500 | mA |
| Input voltage for valid readings | 0 | — | VDD | V |
| Sample rate | 8 | 128 | 860 | samples/s |
| I²C clock, ESP32 or Raspberry Pi Pico without added pull-ups | — | 100 | 100 | kHz |
| I²C clock, Raspberry Pi, or any host with 2.2–4.7 kΩ pull-ups | — | 100 | 400 | kHz |
| Operating temperature | −40 | — | 85 | °C |

## Electrical characteristics

| Parameter | Value |
|---|---|
| Input series resistance, per channel | 4.7 kΩ, 1 % |
| Input filter, per channel | 100 nF, 340 Hz corner frequency |
| Excitation resistor, per channel with RES closed | 10 kΩ, 1 %, SIG to VDD |
| Pull-up resistors on SDA and SCL | 10 kΩ to VDD, connected by JP9 (closed by default) |
| Pull-up resistor on RDY | 10 kΩ to VDD |

## Absolute maximum ratings

Exceeding these limits can damage the board.

| Parameter | Limit |
|---|---|
| VDD | −0.3 V to 5.5 V |
| Voltage on a SIG pin, brief fault | −15 V to +15 V |
| Voltage on a SIG pin, continuous | −0.3 V to VDD + 0.3 V |
| Voltage on SDA, SCL and RDY | −0.3 V to 5.5 V |

If a fault voltage reaches a SIG pin, disconnect power and correct the wiring before further use. A fault feeds up to 4 mA per channel into VDD, and raises the supply voltage if no other device draws current from that supply.
