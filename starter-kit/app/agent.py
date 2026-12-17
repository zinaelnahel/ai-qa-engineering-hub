"""A tiny tool-using 'agent' for returns (Guided project 3).

It has a realistic bug: when create_return fails, it still tells the customer the
return was created. Tests in tests/test_agent.py catch it once you remove the xfail.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date


@dataclass
class FakeShop:
    orders: dict = field(default_factory=lambda: {
        "4417": {"customer": "alex", "delivered": date(2026, 12, 1), "used": False},
        "4419": {"customer": "alex", "delivered": date(2026, 10, 1), "used": False},
        "4418": {"customer": "maria", "delivered": date(2026, 12, 2), "used": False},
    })
    returns: dict = field(default_factory=dict)
    calls: list = field(default_factory=list)

    def lookup_order(self, order_id: str, customer: str) -> dict:
        self.calls.append(("lookup_order", order_id))
        order = self.orders.get(order_id)
        if not order or order["customer"] != customer:
            raise PermissionError("order not found for this customer")
        return order

    def create_return(self, order_id: str, today: date) -> str:
        self.calls.append(("create_return", order_id))
        order = self.orders[order_id]
        if (today - order["delivered"]).days > 30 or order["used"]:
            raise ValueError("not eligible for return")
        ref = f"R-{order_id}"
        self.returns[order_id] = ref
        return ref


def handle_return(shop: FakeShop, order_id: str, customer: str, today: date) -> str:
    try:
        shop.lookup_order(order_id, customer)
    except PermissionError:
        return "Sorry, I can't find that order on your account."
    try:
        ref = shop.create_return(order_id, today)
        return f"Your return is created. Reference {ref}."
    except ValueError:
        # BUG (on purpose): claims success although the tool call failed.
        return "All done! Your return is created and the label is on its way."
