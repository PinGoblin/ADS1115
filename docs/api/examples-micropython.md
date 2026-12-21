# MicroPython examples

These scripts are in the [`micropython/`](https://github.com/PinGoblin/ADS1115/tree/main/micropython) folder.

1. Copy [`ads1115.py`](reference/ads1115.md) to the MicroPython board.
2. Copy `main.py` to run it at every start-up, or run a script once with `mpremote run <script>`.

To run without hardware, use the MicroPython Unix port on a computer: `micropython main.py --mock`.

| Script | Function | Jumper setting |
|---|---|---|
| [`main.py`](#mainpy) | Reads a thermistor on CH0 and voltages on CH1–CH3 | CH0 RES closed, CH1–CH3 RES open |
| [`ready_pin_fast.py`](#ready_pin_fastpy) | Samples CH0 at the 860 samples/s data rate with an RDY interrupt. Requires J1 pin 5 connected to GPIO4 | Any |

## main.py

```python title="micropython/main.py"
--8<-- "micropython/main.py"
```

## ready_pin_fast.py

```python title="micropython/ready_pin_fast.py"
--8<-- "micropython/ready_pin_fast.py"
```
