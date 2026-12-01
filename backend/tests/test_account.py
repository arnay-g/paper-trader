from decimal import Decimal

import pytest

from app.account import Account


def test_new_account_starts_with_cash_and_no_positions():
    account = Account(Decimal("10000"))

    assert account.cash == Decimal("10000")
    assert account.positions == {}
    assert account.realized_pnl == Decimal("0")


def test_account_can_start_with_zero_cash():
    # should not produce any error
    account = Account(Decimal("0"))

    assert account.cash == Decimal("0")
    

def test_starting_cash_cannot_be_negative():
    # should produce ValueError 
    with pytest.raises(ValueError):
        Account(Decimal("-100"))


def test_buy_reduces_cash_and_creates_position():
    account = Account(Decimal("10000"))

    account.buy("NVDA", 10, Decimal("200"))

    assert account.cash == Decimal("8000")
    assert "NVDA" in account.positions
    assert account.positions["NVDA"].quantity == 10


def test_buying_without_enough_cash_changes_nothing():
    account = Account(Decimal("800"))
    with pytest.raises(ValueError):
        account.buy("NVDA", 10, Decimal("80.1"))

    assert account.cash == Decimal("800")
    assert "NVDA" not in account.positions


def test_sell_adds_cash_and_records_realized_pnl():
    account = Account(Decimal("10000"))
    account.buy("NVDA", 10, Decimal("200"))
    account.buy("NVDA", 10, Decimal("190"))
    realized_pnl = account.sell("NVDA", 10, Decimal("140"))

    assert account.positions["NVDA"].quantity == 10
    assert account.cash == Decimal("7500")
    # our sell function for this class must return the realized pnl for this transaction
    assert realized_pnl == Decimal("-550")
    assert account.realized_pnl == Decimal("-550")


def test_sell_everything_removes_position():
    account = Account(Decimal("10000"))
    account.buy("NVDA", 10, Decimal("100"))
    account.sell("NVDA", 10, Decimal("220"))

    assert "NVDA" not in account.positions


def test_sell_shares_not_owned_should_not_change_cash():
    account = Account(Decimal("10000"))
    with pytest.raises(ValueError):
        account.sell("NVDA", 10, Decimal("100"))

    assert account.cash == Decimal("10000")
    assert account.positions == {}


def test_symbols_are_case_and_space_insensitive():
    account = Account(Decimal("10000"))
    account.buy("NVDA", 10, Decimal("100"))
    account.sell(" nvda", 5, Decimal("100"))

    assert account.positions[" NVDA    "].quantitiy == 5
    assert "nvda" not in account.positions
    assert " nvda" not in account.positions
    assert "NVDA" in account.positions


