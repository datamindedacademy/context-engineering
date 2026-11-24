"""The agent's tools. Yours to change.

In Agno a tool is a Python function. Agno turns its name, its type hints and
its docstring into the tool definition that the model reads at every call.
So the docstring is context: write it for the model.

What the function returns is the tool result. It enters the context too.

A Toolkit is Agno's way to group tools: add a method, then add it to the
list in __init__.
"""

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
