import math

import pytest

from exitdoor import risk


def test_sell_impact_cpmm():
    # selling 10% of the token side's depth -> 10/110 average shortfall
    assert risk.sell_impact(10_000, 100_000) == pytest.approx(10_000 / 110_000)
    assert risk.sell_impact(0, 100) == 0
    assert risk.sell_impact(5, 0) == 1.0


def test_buy_impact_cpmm():
    assert risk.buy_impact(1_000, 100_000) == pytest.approx(0.01)
    assert math.isinf(risk.buy_impact(1, 0))


def test_max_sell_is_inverse_of_impact():
    for depth in (1_000, 250_000, 9e6):
        for s in (0.005, 0.02, 0.15):
            size = risk.max_sell_for_impact(s, depth)
            assert risk.sell_impact(size, depth) == pytest.approx(s)


def test_cpmm_matches_explicit_pool_math():
    # explicit x*y=k: x tokens, y quote, price y/x. Sell dx and compare average price to mid.
    x, y = 1_000_000.0, 50_000.0          # token side worth $50k at mid price 0.05
    mid = y / x
    dx = 200_000.0                        # $10k of token at mid
    out = y - (x * y) / (x + dx)
    shortfall = 1 - (out / dx) / mid
    assert risk.sell_impact(dx * mid, y) == pytest.approx(shortfall)


def test_vol_and_drawdown():
    closes = [100 * (1.01 if i % 2 else 0.99) ** 1 for i in range(48)]
    v = risk.daily_vol_from_hourly(closes)
    assert v is not None and v > 0
    assert risk.daily_vol_from_hourly([1, 2, 3]) is None
    assert risk.max_drawdown([100, 120, 60, 90]) == pytest.approx(0.5)


def test_var_capped_at_value():
    assert risk.var_95_1d(100, 2.0) == 100
    assert risk.var_95_1d(100, 0.1) == pytest.approx(16.45)
    assert risk.var_95_1d(100, None) is None


def test_days_to_exit_and_dispersion():
    assert risk.days_to_exit(1_000, 100_000, 0.1) == pytest.approx(0.1)
    assert math.isinf(risk.days_to_exit(1, 0, 0.1))
    assert risk.dispersion([1.0, 1.02, 0.98]) == pytest.approx(0.04)
    assert risk.dispersion([1.0]) is None


def test_caps_and_binding():
    caps = risk.size_caps(100_000, 50_000, 0.1, 10_000, 0.02, 0.1, 1.0, 0.02)
    assert caps["liquidity"] == pytest.approx(0.02 * 100_000 / 0.98)
    assert caps["volume"] == pytest.approx(5_000)
    assert caps["volatility"] == pytest.approx(10_000 * 0.02 / (1.645 * 0.1))
    assert risk.binding(caps)[0] == "volatility"
    assert "volatility" not in risk.size_caps(1, 1, 0.1, 0, 0.02, 0.1, 1, 0.02)
