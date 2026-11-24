"""The agent's tools. Yours to change.

In Agno a tool is a plain Python function. Agno turns its name, its type
hints and its docstring into the tool definition that the model reads at
every call. So the docstring is context: write it for the model.

What the function returns is the tool result. It enters the context too.
"""

import json

from store import Store


def make_tools(store: Store) -> list:
    """The tools, bound to one store."""

    def read_orders(customer_id: str) -> str:
        """Read the orders of a customer.

        Args:
            customer_id: The customer's id, for example c-1042.
        """
        return json.dumps(store.orders_of(customer_id), indent=2)


    return [read_orders]
