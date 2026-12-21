# Raspberry Pi library and examples

Full documentation, including the API reference: https://pingoblin.github.io/ADS1115/

The `pingoblin_ads1115` package reads the PinGoblin ADS1115 over I²C with [`smbus2`](https://pypi.org/project/smbus2/). It is thread-safe and shares its interface with the MicroPython `ads1115` module.

```bash
sudo raspi-config        # Interface Options -> I2C -> Enable, then reboot
i2cdetect -y 1           # default address: 48
python3 -m venv ~/ads-env && source ~/ads-env/bin/activate
pip install "git+https://github.com/PinGoblin/ADS1115#subdirectory=python"
python3 01_read_all_channels.py
```

| Script | Function | Jumper setting |
|---|---|---|
| `01_read_all_channels.py` | Prints raw counts and volts for CH0–CH3 | RES open |
| `02_thermistor_ntc.py` | Reads temperature from a 10 kΩ NTC thermistor. Optional VDD measurement on a spare channel | RES closed on the NTC channel |
| `03_light_and_pot.py` | Reads a potentiometer as a percentage, and a bare LDR as resistance and light level | CH0 RES open, CH1 RES closed |
| `04_multiple_boards.py` | Finds up to four boards (0x48–0x4B) and reads 16 channels | A different address on each board |
| `05_csv_logger.py` | Logs all channels to CSV: `python3 05_csv_logger.py 60 log.csv` | Any |
| `06_calibrate.py` | Performs one-point gain calibration and saves it to `calibration.json` | RES open on the channel being calibrated |

## Package contents (`pingoblin_ads1115`)

| Name | Purpose |
|---|---|
| `ADS1115(bus=1, address=0x48, fsr=4.096, rate=128)` | One board on I²C bus 1 |
| `adc.read_voltage(ch, samples=1)`, `adc.read_raw(ch)` | Single-ended reading in volts or counts |
| `adc.read_differential(pos, neg, samples=1)` | Voltage between two inputs |
| `adc.enable_ready_pin()`, `adc.start(ch)`, `adc.result_voltage()` | Conversions signalled by the RDY pin |
| `find_boards(bus=1)` | Finds every board at 0x48–0x4B |
| `MockBus(volts=DEFAULT_VOLTS, addresses=(0x48,))` | Simulated bus: Pass it as `bus` to run without hardware. Every example accepts `--mock` |
| `BusError`, `InputRangeError` | Raised when a board does not answer, or a reading reaches the full-scale range. The message states the corrective action |
| `resistance_from_voltage(v_adc, vdd=VDD_NOMINAL)` | Sensor resistance with the RES jumper closed: `10k × V / (VDD − V)` |
| `ntc_celsius(r_ntc, r0=10000, t0_c=25, beta=3950)` | Thermistor temperature (Beta equation) |
| `percent_of_range(v_adc, v_min=0, v_max=VDD_NOMINAL)` | Voltage as a percentage of a range |
| `load_calibration(path=None)`, `apply_calibration(v_adc, ch, cal)`, `save_calibration(cal, path=None)` | Per-channel gain correction, stored in `calibration.json` in the working directory |

For accurate resistive readings, measure VDD between TP5 and TP6 and pass the value as `vdd`.
