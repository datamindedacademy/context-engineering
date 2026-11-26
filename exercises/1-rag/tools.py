"""The agent's tools. The docstring of a tool is what the model reads about it."""

import json

from agno.tools import Toolkit

from support.store import store


class StoreTools(Toolkit):
    def __init__(self):
        super().__init__(name="store", tools=[self.read_orders])

    def read_orders(self, customer_id: str) -> str:
        """Read the orders of a customer.

        Args:
            customer_id: The customer's id, for example c-1042.
        """
        return json.dumps(store.orders_of(customer_id), indent=2)
