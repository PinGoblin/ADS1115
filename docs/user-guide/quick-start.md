# Quick start

Wire the PinGoblin ADS1115 to the host, install the library and run the first example. The default I²C address is 0x48.

!!! danger "Connect VDD to the host's 3.3 V pin, never 5 V"
    A 5 V supply on J1 can damage a Raspberry Pi or ESP32.

## Raspberry Pi wiring

| PinGoblin ADS1115 J1 | Raspberry Pi header |
|---|---|
| 1 GND **(Required)** | Pin 6 (GND) |
| 2 VDD **(Required)** | Pin 1 (3V3) |
| 3 SCL **(Required)** | Pin 5 (GPIO3 / SCL) |
| 4 SDA **(Required)** | Pin 3 (GPIO2 / SDA) |
| 5 RDY (Optional) | Any free GPIO |

## ESP32 DevKit wiring

| PinGoblin ADS1115 J1 | ESP32 DevKit |
|---|---|
| 1 GND **(Required)** | GND |
| 2 VDD **(Required)** | 3V3 |
| 3 SCL **(Required)** | GPIO22 |
| 4 SDA **(Required)** | GPIO21 |
| 5 RDY (Optional) | GPIO4 (used by `ready_pin_fast.py`) |

## Raspberry Pi software

1. Run `sudo raspi-config`, select Interface Options → I2C → Enable, then reboot.
2. Run `i2cdetect -y 1`. Confirm that `48` appears in the output.
3. Install the library in a virtual environment:
    1. `python3 -m venv ~/ads-env`
    2. `source ~/ads-env/bin/activate`
    3. `pip install "git+https://github.com/PinGoblin/ADS1115#subdirectory=python"`
4. Copy the [`python`](https://github.com/PinGoblin/ADS1115/tree/main/python) folder from the repository to the Raspberry Pi.
5. In that folder, run `python3 01_read_all_channels.py`.

## ESP32 software (MicroPython)

1. Install MicroPython on the ESP32.
2. Copy `ads1115.py` and `main.py` from the [`micropython`](https://github.com/PinGoblin/ADS1115/tree/main/micropython) folder to the ESP32 with Thonny or `mpremote cp`.
3. Reset the ESP32. Readings print once per second.

Unconnected channels show random values. See [Connecting sensors](connecting-sensors.md) for sensor wiring.
