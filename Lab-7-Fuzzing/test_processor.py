import math

from hypothesis import given, strategies as st
from processor import calculate_dimensional_weight, format_tracking_label, parse_package_manifest


@given(st.text() | st.none())
def test_calculate_dimensional_weight_no_crash(s):
    try:
        result = calculate_dimensional_weight(s)
    except Exception as e:
        assert False, f"calculate_dimensional_weight crashed with: {e!r}"
    # Property: result is None (invalid input) or a finite, non-negative float
    assert result is None or (math.isfinite(result) and result >= 0)


@given(st.text() | st.none())
def test_format_tracking_label_safe(s):
    try:
        result = format_tracking_label(s)
    except Exception as e:
        assert False, f"format_tracking_label crashed with: {e!r}"
    # Property: result is None (invalid input) or "<LETTER>-<6+ digits>"
    if result is not None:
        prefix, _, number = result.partition("-")
        assert len(prefix) == 1 and prefix.isalpha() and prefix.isupper()
        assert number.isdigit() and len(number) >= 6


@given(st.text() | st.none())
def test_parse_package_manifest_safe(s):
    try:
        result = parse_package_manifest(s)
    except Exception as e:
        assert False, f"parse_package_manifest crashed with: {e!r}"
    # Property: result is None (invalid input) or a finite, non-negative float
    assert result is None or (math.isfinite(result) and result >= 0)


# ---- Extra targeted fuzz tests: valid inputs must still work ----
@given(st.floats(min_value=0.1, max_value=1000),
       st.floats(min_value=0.1, max_value=1000),
       st.floats(min_value=0.1, max_value=1000))
def test_valid_dimensions_give_expected_weight(length, width, height):
    result = calculate_dimensional_weight(f"{length}x{width}x{height}")
    assert result == round(length * width * height / 5000.0, 2)


@given(st.sampled_from("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"),
       st.integers(min_value=0, max_value=10**9))
def test_valid_tracking_codes_format_correctly(letter, number):
    assert format_tracking_label(f"{letter}{number}") == f"{letter.upper()}-{number:06d}"


@given(st.floats(min_value=0, max_value=1e6))
def test_valid_manifest_returns_weight(weight):
    assert parse_package_manifest(f'{{"weight": {weight}}}') == weight
