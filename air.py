"""AIR.BY | https://air.by/spravochnik/glava-14-utechki-i-udelnyy-raskhod/"""
import argparse
import math


def checked(*values):
    if any(not math.isfinite(x) or x < 0 for x in values):
        raise ValueError("Use finite non-negative numbers / Нужны конечные неотрицательные числа")


def leakage(capacity, loaded, unloaded):
    """Fixed speed, no productive demand. Nm³/min, min, min -> Nm³/min."""
    checked(capacity, loaded, unloaded)
    duration = loaded + unloaded
    checked(duration)
    if not capacity or not duration:
        raise ValueError("Positive capacity and duration required / Проверьте подачу и время")
    return capacity * (loaded / duration)


def annual(flow, specific, hours, tariff):
    """Nm³/min, kWh/Nm³, h/year, currency/kWh -> kWh/year, currency/year."""
    checked(flow, specific, hours, tariff)
    if hours > 8784 or not specific:
        raise ValueError("Check annual hours and specific energy / Проверьте часы и удельный расход")
    energy = flow * 60 * specific * hours
    cost = energy * tariff
    checked(energy, cost)
    return energy, cost


def main():
    parser = argparse.ArgumentParser(description="AIR.BY • Compressed air leaks / Утечки воздуха")
    parser.add_argument("--lang", choices=["ru", "en"], default="ru")
    modes = parser.add_subparsers(dest="mode", required=True)
    for name, fields in [("leak", ["capacity", "loaded", "unloaded"]),
                         ("cost", ["flow", "specific", "hours", "tariff"])]:
        cmd = modes.add_parser(name)
        for field in fields:
            cmd.add_argument(field, type=float)
    args = parser.parse_args()
    en = args.lang == "en"
    try:
        if args.mode == "leak":
            rate = leakage(args.capacity, args.loaded, args.unloaded)
            print(f"Leak rate: {rate:.6g} Nm³/min" if en else f"Утечка: {rate:.6g} нм³/мин")
        else:
            energy, cost = annual(args.flow, args.specific, args.hours, args.tariff)
            print(f"Annual energy: {energy:.2f} kWh" if en else f"За год: {energy:.2f} кВт·ч")
            print(f"Annual cost: {cost:.2f} (tariff currency)" if en
                  else f"Стоимость за год: {cost:.2f} (в валюте тарифа)")
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
