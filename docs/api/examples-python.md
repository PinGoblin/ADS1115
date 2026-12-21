# Raspberry Pi examples

These scripts are in the [`python/`](https://github.com/PinGoblin/ADS1115/tree/main/python) folder and use the [`pingoblin_ads1115`](reference/pingoblin_ads1115.md) package.

1. Activate the virtual environment that contains the package.
2. Run `python3 <script>`. Add `--mock` to run without hardware.
3. Press Ctrl+C to stop.

| Script | Function | Jumper setting |
|---|---|---|
| [`01_read_all_channels.py`](#01_read_all_channelspy) | Prints raw counts and volts for CH0–CH3 | RES open |
| [`02_thermistor_ntc.py`](#02_thermistor_ntcpy) | Reads temperature from a 10 kΩ NTC thermistor. Optional VDD measurement on a spare channel | RES closed on the NTC channel |
| [`03_light_and_pot.py`](#03_light_and_potpy) | Reads a potentiometer as a percentage, and a bare LDR as resistance and light level | CH0 RES open, CH1 RES closed |
| [`04_multiple_boards.py`](#04_multiple_boardspy) | Finds boards at 0x48–0x4B and reads up to 16 channels | A different address on each board |
| [`05_csv_logger.py`](#05_csv_loggerpy) | Logs averaged readings to CSV, for example `python3 05_csv_logger.py 60 log.csv` | Any |
| [`06_calibrate.py`](#06_calibratepy) | Performs one-point gain calibration and saves it to `calibration.json`. Examples 01, 02 and 05 apply it | RES open on the channel being calibrated |

## 01_read_all_channels.py

```python title="python/01_read_all_channels.py"
--8<-- "python/01_read_all_channels.py"
```

## 02_thermistor_ntc.py

```python title="python/02_thermistor_ntc.py"
--8<-- "python/02_thermistor_ntc.py"
```

## 03_light_and_pot.py

```python title="python/03_light_and_pot.py"
--8<-- "python/03_light_and_pot.py"
```

## 04_multiple_boards.py

```python title="python/04_multiple_boards.py"
--8<-- "python/04_multiple_boards.py"
```

## 05_csv_logger.py

```python title="python/05_csv_logger.py"
--8<-- "python/05_csv_logger.py"
```

## 06_calibrate.py

```python title="python/06_calibrate.py"
--8<-- "python/06_calibrate.py"
```
