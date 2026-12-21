# Troubleshooting

Check the symptoms in order from the top of the table.

| Symptom | Likely cause | Fix |
|---|---|---|
| Board not found, and 0 V between TP5 and TP6 | No supply on VDD | Check the wires from J1 pin 2 to the host's 3.3 V pin and from J1 pin 1 to GND |
| `i2cdetect` shows no address, or `No answer from the board at 0x48` | I²C disabled, SDA and SCL swapped, or GND not connected | Enable I²C with `sudo raspi-config`. Check the wiring to Raspberry Pi pins 3, 5 and 6 |
| Board appears at an unexpected address | Incorrect address jumper setting | Check JP1–JP4. Close one jumper only |
| No address appears after setting 0x4A or 0x4B | JP1 not fully cut | Cut JP1 again and confirm with a multimeter that its pads are not connected |
| Board remains at 0x49 after closing JP3 or JP4 | JP2 still closed | Remove the solder from JP2 |
| No device responds after cutting JP9 | No pull-up resistors on SDA and SCL | Bridge JP9 with solder, or fit 2.2–4.7 kΩ resistors from SDA and SCL to 3.3 V |
| ESP32 I²C errors at 400 kHz | Pull-up resistance too high for 400 kHz | Set `freq=100_000`, or fit 2.2–4.7 kΩ resistors from SDA and SCL to 3.3 V |
| ESP32 `BusError: No answer from the board at 0x48` | Incorrect pins or address | Connect SCL to GPIO22 and SDA to GPIO21, then run `i2c.scan()` |
| Random readings on an unconnected channel | Normal behaviour of an open input | Connect a sensor, or ignore the channel |
| Bare resistive sensor reads 0 V | RES jumper open, or sensor shorted | Close the channel's RES jumper. Check the sensor wiring |
| Channel always reads VDD | RES jumper closed with no sensor connected, or a broken sensor wire | Check the sensor and its wiring. For a voltage-output sensor, open the RES jumper |
| Voltage-output sensor reads high | RES jumper closed | Remove the solder from the RES jumper with solder wick |
| Temperature incorrect by several degrees | Incorrect Beta value or VDD in the script | Set the datasheet Beta value and the measured VDD. See [Accuracy and calibration](accuracy.md) |
| Reading does not rise above the supply voltage | Input voltage exceeds VDD | Reduce the voltage at SIG to below VDD with a resistor divider |
| `InputRangeError: CHn is at the ±4.096 V full-scale limit` | Input voltage exceeds the full-scale range | Set the range given in the message, for example `fsr=6.144` on a board powered from 5 V |
| Noisy readings | Long unshielded cable or noisy supply | Use twisted or shielded cable, average several readings, or reduce the data rate |
| `ModuleNotFoundError` for `pingoblin_ads1115` or `smbus2` | Package not installed, or virtual environment not active | Activate the environment and run `pip install "git+https://github.com/PinGoblin/ADS1115#subdirectory=python"` |
| `PermissionError` or `FileNotFoundError` for `/dev/i2c-1` | I²C disabled | Enable I²C with `sudo raspi-config`, then reboot |
| `No ready pulses` from `ready_pin_fast.py` | RDY not connected | Connect J1 pin 5 to GPIO4 |
