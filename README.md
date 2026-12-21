# PinGoblin ADS1115 – 4-channel 16-bit ADC board

The PinGoblin ADS1115 adds four 16-bit analogue inputs to a Raspberry Pi, ESP32 or other I²C host. Each channel has a 3-pin sensor header (GND, VDD, SIG) and a solder jumper for resistive sensors.

**Documentation:** https://pingoblin.github.io/ADS1115/ (user guide and API reference)

## Contents

| Folder | Contents |
|---|---|
| [`python/`](python/) | Raspberry Pi: `pingoblin_ads1115` package and six example scripts |
| [`micropython/`](micropython/) | ESP32 / MicroPython: `ads1115.py` module and two example scripts |
| [`docs/`](docs/) | MkDocs source for the documentation site |
| [`tests/`](tests/) | Unit tests on simulated hardware |

## Quick start (Raspberry Pi)

```bash
sudo raspi-config        # Interface Options -> I2C -> Enable, then reboot
i2cdetect -y 1           # default address: 48
python3 -m venv ~/ads-env && source ~/ads-env/bin/activate
pip install "git+https://github.com/PinGoblin/ADS1115#subdirectory=python"
cd python && python3 01_read_all_channels.py
```

## Quick start (ESP32, MicroPython)

1. Connect SCL to GPIO22 and SDA to GPIO21.
2. In the `micropython` folder, run `mpremote cp ads1115.py main.py :`, or copy both files with Thonny.
3. Reset the ESP32.

## Wiring

| J1 pin | Host |
|---|---|
| 1 GND (Required) | GND |
| 2 VDD (Required) | 3V3 |
| 3 SCL (Required) | SCL |
| 4 SDA (Required) | SDA |
| 5 RDY (Optional) | GPIO input |

**Never power the board from 5 V when it is wired to a Raspberry Pi or ESP32.** This can damage the host.

**Never swap VDD and GND.** Reversed polarity destroys the board.

## Jumpers

| RES jumper (per channel) | Sensor type |
|---|---|
| Open (default) | Voltage-output sensors and modules (0 V to VDD): Analogue modules, potentiometers, TMP36 |
| Closed | Bare resistive sensors between SIG and GND: 10 kΩ NTC thermistor, LDR, force-sensitive resistor, flex sensor |

The default I²C address is 0x48 (JP1). For 0x49, 0x4A or 0x4B, cut JP1 and close JP2, JP3 or JP4. See [Configuration](https://pingoblin.github.io/ADS1115/user-guide/configuration/).

## Documentation

The documentation source is in `docs/`. CI builds it for every pull request and publishes it to GitHub Pages from `main`. To preview it locally:

```bash
pip install -r requirements-docs.txt
mkdocs serve
```

The API reference is generated from the Google-style docstrings with mkdocstrings.

## Tests

The tests cover both libraries, every example and the documentation. They require only the Python standard library. CI runs them on Python 3.11, 3.12 and 3.13.

```bash
python3 -m unittest discover -s tests
```

## Licence

MIT. See [LICENSE](LICENSE).
