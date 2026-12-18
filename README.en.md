# Compressed air leak calculators

[Русский](README.md) · **English** · [AIR.BY](https://air.by/) · [Compressed Air Handbook, chapter 14 (Russian)](https://air.by/spravochnik/glava-14-utechki-i-udelnyy-raskhod/)

Download [air.py](air.py) and run it with Python 3.9+ from the download directory. No dependencies. Use decimal points.

## 1. [Leak rate from load and unload times](https://air.by/spravochnik/glava-14-utechki-i-udelnyy-raskhod/#14-2)

Use one fixed-speed compressor cycling at stable pressure with all productive demand off. Enter rated capacity at operating pressure (Nm³/min), total loaded minutes and total unloaded minutes over complete cycles. Other air uses inflate this estimate.

```sh
python air.py --lang en leak 6 18 42
```

6 × 18 / (18 + 42) = **1.8 Nm³/min**

## 2. [Annual cost of leaking air](https://air.by/spravochnik/glava-14-utechki-i-udelnyy-raskhod/#14-3)

Enter leak rate (Nm³/min), specific energy (kWh/Nm³), hours under pressure per year and electricity price per kWh. Use the same volume reference conditions throughout. The independent example below uses an illustrative tariff.

```sh
python air.py --lang en cost 0.5 0.12 4000 0.4
```

0.5 × 60 × 0.12 × 4000 = **14 400 kWh/year**  
14 400 × 0.40 = **5 760 BYN/year**

Assumes constant leakage and specific energy. Actual savings depend on compressor controls and the load profile.

Run tests with both files in the same folder — `python -m unittest test_air`.
