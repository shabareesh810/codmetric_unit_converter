# Codmetric Task 4 - Unit Converter
from typing import Callable, Dict, Tuple

def c_to_f(x): return x * 9/5 + 32
def f_to_c(x): return (x - 32) * 5/9
def c_to_k(x): return x + 273.15
def k_to_c(x): return x - 273.15

def km_to_mi(x): return x * 0.621371
def mi_to_km(x): return x / 0.621371
def m_to_ft(x):  return x * 3.28084
def ft_to_m(x):  return x / 3.28084

def kg_to_lb(x): return x * 2.20462
def lb_to_kg(x): return x / 2.20462
def g_to_oz(x):  return x / 28.3495
def oz_to_g(x):  return x * 28.3495

# mapping: (from, to) -> (func, from_unit, to_unit)
CONVERSIONS: Dict[Tuple[str, str], Tuple[Callable[[float], float], str, str]] = {
    ("temp", "C->F"): (c_to_f, "°C", "°F"),
    ("temp", "F->C"): (f_to_c, "°F", "°C"),
    ("temp", "C->K"): (c_to_k, "°C", "K"),
    ("temp", "K->C"): (k_to_c, "K", "°C"),

    ("dist", "km->mi"): (km_to_mi, "km", "mi"),
    ("dist", "mi->km"): (mi_to_km, "mi", "km"),
    ("dist", "m->ft"):  (m_to_ft,  "m",  "ft"),
    ("dist", "ft->m"):  (ft_to_m,  "ft", "m"),

    ("wt", "kg->lb"): (kg_to_lb, "kg", "lb"),
    ("wt", "lb->kg"): (lb_to_kg, "lb", "kg"),
    ("wt", "g->oz"):  (g_to_oz,  "g",  "oz"),
    ("wt", "oz->g"):  (oz_to_g,  "oz", "g"),
}

MENUS = {
    "1": ("Temperature", ["C->F", "F->C", "C->K", "K->C"]),
    "2": ("Distance",    ["km->mi", "mi->km", "m->ft", "ft->m"]),
    "3": ("Weight",      ["kg->lb", "lb->kg", "g->oz", "oz->g"]),
}

def get_float(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid number. Try again.")

def choose(options):
    for i, opt in enumerate(options, 1):
        print(f"{i}. {opt}")
    choice = input("Choose: ").strip()
    if choice.isdigit() and 1 <= int(choice) <= len(options):
        return options[int(choice)-1]
    print("Invalid choice.")
    return None

def main():
    print("=== Unit Converter ===")
    while True:
        print("\nCategory:")
        for key, (title, _) in MENUS.items():
            print(f"{key}. {title}")
        print("4. Exit")
        cat = input("Select: ").strip()
        if cat == "4":
            print("Bye!")
            break
        if cat not in MENUS:
            print("Invalid category.")
            continue

        title, opts = MENUS[cat]
        print(f"\n{title} conversions:")
        opt = choose(opts)
        if not opt:
            continue

        key = ("temp" if cat=="1" else "dist" if cat=="2" else "wt", opt)
        func, from_u, to_u = CONVERSIONS[key]
        value = get_float(f"Enter value in {from_u}: ")
        result = func(value)
        print(f"Result: {value} {from_u} = {result:.4f} {to_u}")

if __name__ == "__main__":
    main()
