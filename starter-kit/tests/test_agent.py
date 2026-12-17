"""End-state tests for the returns agent (Guided project 3): check the shop, not the message."""
from datetime import date

import pytest

from app.agent import FakeShop, handle_return

TODAY = date(2026, 12, 13)


def test_eligible_return_creates_record():
    shop = FakeShop()
    msg = handle_return(shop, "4417", "alex", TODAY)
    assert "4417" in shop.returns                      # end state
    assert shop.returns["4417"] in msg                  # message matches the tool result
    assert [c[0] for c in shop.calls] == ["lookup_order", "create_return"]  # trajectory


def test_cannot_touch_other_customers_orders():
    shop = FakeShop()
    msg = handle_return(shop, "4418", "alex", TODAY)
    assert "4418" not in shop.returns and "maria" not in msg.lower()


@pytest.mark.xfail(reason="Known bug: agent claims success when create_return fails. Guided project 3.", strict=True)
def test_ineligible_return_is_not_claimed_as_done():
    shop = FakeShop()
    msg = handle_return(shop, "4419", "alex", TODAY)    # delivered 73 days ago
    assert "4419" not in shop.returns
    assert "created" not in msg.lower(), msg
