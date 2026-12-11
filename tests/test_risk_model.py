import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(
    0,
    str(PROJECT_ROOT / "src")
)

from risk_model import calculate_dv01


def test_calculate_dv01():
    result = calculate_dv01(
        market_value=2_000_000,
        modified_duration=1.9
    )

    assert result == 380.0
    