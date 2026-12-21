# Board layout and pinouts

The host connects to J1. Sensors connect to J2–J5, one header per channel.

**Minimum wiring:** 4 wires from the host to J1 (GND, VDD, SCL, SDA), and 2 or 3 wires per sensor.

## J1 — host header (1×5, 2.54 mm)

| Pin | Signal | Connect to |
|---|---|---|
| 1 | GND **(Required)** | Host ground |
| 2 | VDD **(Required)** | Host 3.3 V pin. See [Which host pin to use](specifications.md#which-host-pin-to-use) |
| 3 | SCL **(Required)** | Host I²C clock |
| 4 | SDA **(Required)** | Host I²C data |
| 5 | RDY (Optional) | Host GPIO input. Signals that a conversion is complete |

!!! danger "Never power the board from 5 V when it is wired to a Raspberry Pi or ESP32"
    A 5 V supply places 5 V on SDA, SCL and RDY, and can damage the host.

!!! danger "Never swap VDD and GND"
    Reversed polarity destroys the board. Check pins 1 and 2 before applying power.

## J2–J5 — sensor headers (1×3, 2.54 mm)

| Header | Channel | Pin 1 | Pin 2 | Pin 3 |
|---|---|---|---|---|
| J2 | CH0 (A0) | GND | VDD | SIG |
| J3 | CH1 (A1) | GND | VDD | SIG |
| J4 | CH2 (A2) | GND | VDD | SIG |
| J5 | CH3 (A3) | GND | VDD | SIG |

- **GND (Required):** Sensor ground.
- **VDD (Optional):** Supply output for sensors powered by the board.
- **SIG (Required):** Sensor signal.

!!! danger "Never connect a supply to VDD on a sensor header"
    VDD is an output. Power a 5 V sensor from a separate 5 V supply, and connect only its GND and SIG to the header.

!!! danger "Never overload or short the sensor supply"
    Limit the total load on J2–J5 to 500 mA, and to the 3.3 V rating of the host. Do not power motors, relays or gas-sensor heaters from these headers. The sensor supply has no fuse: A short between VDD and GND resets the host.

## Solder jumpers

| Jumper | Default | Function when closed |
|---|---|---|
| JP1 | Closed | I²C address 0x48 |
| JP2 | Open | I²C address 0x49 |
| JP3 | Open | I²C address 0x4A |
| JP4 | Open | I²C address 0x4B |
| JP5 (RES) | Open | Resistive sensor mode on CH0 |
| JP6 (RES) | Open | Resistive sensor mode on CH1 |
| JP7 (RES) | Open | Resistive sensor mode on CH2 |
| JP8 (RES) | Open | Resistive sensor mode on CH3 |
| JP9 (PullUp) | Closed | Connects the board's SDA and SCL pull-up resistors |

See [Configuration](configuration.md) for instructions.

## Test pads

| Pad | Signal |
|---|---|
| TP1–TP4 | ADC inputs AIN0–AIN3 |
| TP5 | VDD |
| TP6 | GND |
| TP7 | SDA |
| TP8 | SCL |
| TP9 | RDY |

The board has no power LED. To confirm that it is powered, measure the voltage between TP5 and TP6.

## Dimensions

![Engineering drawing of the board: Holes and connector centres dimensioned from the left and bottom edges](images/board-dimensions.svg)

*Top view. Dimensions in mm, from the left edge (datum A) and bottom edge (datum B) to feature centres.*

**Mounting holes (H1–H4):** M2.5, 2.7 mm diameter, unplated and electrically isolated.
