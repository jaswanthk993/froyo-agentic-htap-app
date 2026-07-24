"""
Minimal agent loop: routes a natural-language message to one of the
tools in tools.py by keyword/pattern matching, extracts parameters, and
executes it -- a stand-in for the ADK agent's LLM-driven tool routing.
"""
import re
from tools import check_allergens, place_order


def handle_message(message: str) -> str:
    text = message.lower()

    order_match = re.search(r"order (\d+)\s+(.+?)\s+for\s+(\w+)", text)
    if order_match:
        quantity, product, customer = order_match.groups()
        result = place_order(customer.title(), product.strip(), int(quantity))
        if "error" in result:
            return result["error"]
        return f"Order #{result['order_id']} placed for {customer.title()}: {quantity}x {product.strip()}."

    if "allerg" in text:
        product_match = re.search(r"(?:does|is)\s+(.+?)\s+(?:contain|have)", text)
        product = product_match.group(1) if product_match else text
        allergens = check_allergens(product)
        if not allergens:
            return f"No known allergens found for '{product}'."
        return f"{product.title()} contains: {', '.join(allergens)}."

    return "I can check allergens or place orders -- try 'Does Midnight Swirl have allergens?' or 'Order 2 Midnight Swirl for Alice'."
