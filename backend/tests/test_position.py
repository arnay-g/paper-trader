from decimal import Decimal

import pytest

from app.position import Position


def test_two_buys_average_the_cost():
    # Given: an empty NVDA position
    position = Position("NVDA")

    # When: I buy 10 at $200, then 10 more at $220
    position.buy(10, Decimal("200"))
    position.buy(10, Decimal("220"))

    # Then: I hold 20 shares at an average cost of $210
    assert position.quantity == 20
    assert position.average_cost == Decimal("210")


def test_partial_sell_returns_realized_pnl_and_keeps_average_cost():
    # Given: an empty NVDA position
    position = Position("NVDA")

    # When: I buy 10 at $200, then 10 more at $220 and then sell 11 at $140
    position.buy(10, Decimal("200"))
    position.buy(10, Decimal("220"))
    realized_pnl = position.sell(11, Decimal("140"))

    # Then: I hold 9 shares at an average cost of $210
    assert position.quantity == 9

    # avg cost does not change on selling (average base)
    assert position.average_cost == Decimal("210")
    assert realized_pnl == Decimal("-770")


def test_selling_more_than_you_hold():
    # Given: an empty NVDA position
    position = Position("NVDA")

    # When: I buy 10 at $200
    position.buy(10, Decimal("200"))

    # the following should raise ValueError - selling more shares than you have
    with pytest.raises(ValueError):
        position.sell(11, Decimal("220"))


def test_buying_negative_shares():
    # Given: an empty NVDA position
    position = Position("NVDA")
    # When: I buy 10 at $180
    position.buy(10, Decimal("180"))

    # Error that should be raised
    with pytest.raises(ValueError):
        position.buy(-5, Decimal("180"))


def test_selling_negative_shares():
    # Given: an empty NVDA position
    position = Position("NVDA")
    # When: I buy 10 at $180
    position.buy(10, Decimal("180"))

    # Errors that should be raised
    with pytest.raises(ValueError):
        position.sell(-5, Decimal("170"))


def test_buying_zero_shares():
    # Given: an empty NVDA position
    position = Position("NVDA")
    # When: I buy 10 at $180
    position.buy(10, Decimal("180"))

    # Error that should be raised
    with pytest.raises(ValueError):
        position.buy(0, Decimal("180"))


def test_selling_zero_shares():
    # Given: an empty NVDA position
    position = Position("NVDA")
    # When: I buy 10 at $180
    position.buy(10, Decimal("180"))

    # Error that should be raised
    with pytest.raises(ValueError):
        position.sell(0, Decimal("170"))


def test_sell_everything():
    # Given: an empty NVDA position
    position = Position("NVDA")

    # When: I buy 10 at $180 and sell all of them at $170
    position.buy(10, Decimal("180"))
    realized_pnl = position.sell(10, Decimal("170"))

    # reset the average cost test
    assert position.average_cost == Decimal("0")
    assert position.quantity == 0
    assert realized_pnl == -100


def test_price_buy_at_zero():
    # Given: an empty NVDA position
    position = Position("NVDA")

    # When: try buying 10 shares of NVDA at $0
    with pytest.raises(ValueError):
        position.buy(10, Decimal("0"))


def test_price_buy_at_negative():
    # Given: an empty NVDA position
    position = Position("NVDA")

    # When: try buying 10 shares of NVDA at $-10
    with pytest.raises(ValueError):
        position.buy(10, Decimal("-10"))


def test_price_sell_at_zero():
    # Given: an empty NVDA position
    position = Position("NVDA")
    position.buy(10, Decimal("180"))

    # When: try selling 5 shares of NVDA at $0
    with pytest.raises(ValueError):
        position.sell(5, Decimal("0"))


def test_price_sell_at_negative():
    # Given: an empty NVDA position
    position = Position("NVDA")
    position.buy(10, Decimal("180"))

    # When: try selling 5 shares of NVDA at $-10
    with pytest.raises(ValueError):
        position.sell(5, Decimal("-10"))