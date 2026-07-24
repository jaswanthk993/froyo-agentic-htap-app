"""
Declarative tool layer, equivalent to the codelab's tools.yaml deployed
on MCP Toolbox: every operation the agent can perform against the HTAP
database is defined here as a narrow, parameterised function -- never
raw SQL from the LLM.
"""
import sqlite3
from seed import DB


def check_allergens(product_name: str):
    con = sqlite3.connect(DB)
    sql = """
        SELECT a.allergen_name
        FROM consistsof c
        INNER JOIN product p ON c.product_id = p.product_id
        INNER JOIN ingredient i ON c.ingredient_id = i.ingredient_id
        INNER JOIN containsallergen ca ON i.ingredient_id = ca.ingredient_id
        INNER JOIN allergen a ON ca.allergen_name = a.allergen_name
        WHERE UPPER(p.product_name) LIKE UPPER(?)
    """
    rows = con.execute(sql, (f"%{product_name}%",)).fetchall()
    con.close()
    return sorted({r[0] for r in rows})


def place_order(customer_name: str, product_name: str, quantity: int):
    con = sqlite3.connect(DB)
    product = con.execute(
        "SELECT product_id FROM product WHERE product_name LIKE ? LIMIT 1", (f"%{product_name}%",)
    ).fetchone()
    if not product:
        con.close()
        return {"error": f"no product matching '{product_name}'"}
    cur = con.execute(
        "INSERT INTO live_orders (customer_name, product_id, quantity) VALUES (?, ?, ?)",
        (customer_name, product[0], quantity),
    )
    con.commit()
    order_id = cur.lastrowid
    con.close()
    return {"order_id": order_id, "status": "Pending"}


TOOLSET = {
    "check_allergens": check_allergens,
    "place_order": place_order,
}
