"""Shipping package processor: dimensional weight, tracking labels, manifests.

Every parsing function is hardened against bad input. Instead of crashing,
a function returns None when its input is missing, malformed or out of range,
and the caller decides how to report the problem.
"""
import json
import math

MAX_TRACKING_DIGITS = 20


def calculate_dimensional_weight(dimensions_str):
    """Return dimensional weight in kg for a 'LxWxH' string (cm), or None."""
    if not isinstance(dimensions_str, str):
        return None
    parts = dimensions_str.lower().split("x")
    if len(parts) != 3:
        return None
    try:
        length, width, height = (float(part) for part in parts)
    except ValueError:
        return None
    for value in (length, width, height):
        if not math.isfinite(value) or value <= 0:
            return None
    result = round((length * width * height) / 5000.0, 2)
    if not math.isfinite(result):
        return None
    return result


def format_tracking_label(raw_code):
    """Return a label like 'E-000123' from a code like 'E123', or None."""
    if not isinstance(raw_code, str):
        return None
    raw_code = raw_code.strip()
    if len(raw_code) < 2:
        return None
    prefix, digits = raw_code[0], raw_code[1:]
    if not (prefix.isascii() and prefix.isalpha()):
        return None
    if not (digits.isascii() and digits.isdigit()):
        return None
    if len(digits) > MAX_TRACKING_DIGITS:
        return None
    return f"{prefix.upper()}-{int(digits):06d}"


def parse_package_manifest(json_payload):
    """Return the package weight from a JSON manifest string, or None."""
    if not isinstance(json_payload, str):
        return None
    try:
        data = json.loads(json_payload)
    except (ValueError, RecursionError):
        return None
    if not isinstance(data, dict) or "weight" not in data:
        return None
    raw_weight = data["weight"]
    if isinstance(raw_weight, bool):
        return None
    try:
        weight = float(raw_weight)
    except (ValueError, TypeError, OverflowError):
        return None
    if not math.isfinite(weight) or weight < 0:
        return None
    return weight


def main():
    """Prompt for one value per function and print the result."""
    print("==== Running calculate_dimensional_weight ====")
    dims_input = input("Enter dimensions LxWxH in cm (e.g. 20x30x10): ")
    dim_weight = calculate_dimensional_weight(dims_input)
    if dim_weight is None:
        print("Invalid dimensions. Use positive numbers like 20x30x10.")
    else:
        print("Dimensional Weight (kg):", dim_weight)

    print("\n==== Running format_tracking_label ====")
    code_input = input("Enter raw code (e.g. E123): ")
    label = format_tracking_label(code_input)
    if label is None:
        print("Invalid code. Use one letter followed by digits, e.g. E123.")
    else:
        print("Formatted Label:", label)

    print("\n==== Running parse_package_manifest ====")
    json_input = input('Enter manifest JSON (e.g. {"weight": 12.5}): ')
    weight = parse_package_manifest(json_input)
    if weight is None:
        print('Invalid manifest. Expected JSON like {"weight": 12.5}.')
    else:
        print("Manifest Weight:", weight)


if __name__ == "__main__":
    main()
