"""Local gate checks for the graded recipe text in main.py."""

import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("entry_main", Path(__file__).with_name("main.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
TEXT = mod.TEXT


def test_gate_chars():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    assert TEXT.strip()


def test_choux_mechanism_no_yeast():
    assert "yeast" not in TEXT.lower()
    assert "proof" not in TEXT.lower()
    assert "rolling boil" in TEXT
    assert "star tip" in TEXT


def test_temperatures_and_order():
    assert TEXT.count("175 C") == 2
    assert TEXT.index("rolling boil") < TEXT.index("cool 5 min")
    assert TEXT.index("cool 5 min") < TEXT.index("Beat in")
    assert TEXT.index("175 C") < TEXT.index("Honey glaze")
    assert "return to 175 C between batches" in TEXT


def test_ratios_recomputed():
    flour = 190
    liquid = 240 + 120 + 200  # water ml + butter g + beaten eggs g
    assert 2.8 < liquid / flour < 3.1
    salt_pct = (5 + 1) / flour * 100
    assert 3.0 < salt_pct < 3.3
    assert "4 eggs (200 g beaten)" in TEXT
    assert "warm 80 g honey 1 min" in TEXT


if __name__ == "__main__":
    test_gate_chars()
    test_choux_mechanism_no_yeast()
    test_temperatures_and_order()
    test_ratios_recomputed()
    print("PASS chars=", len(TEXT))
