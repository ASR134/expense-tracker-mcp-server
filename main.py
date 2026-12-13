from fastmcp import FastMCP
import os
import sqlite3 # serverless RDBMS

DB_PATH = os.path.join(os.path.dirname(__file__),"expenses.db")
CATEGORIES_PATH = os.path.join(os.path.dirname(__file__),"categories.json")

mcp = FastMCP(name="Expense-server")

def init_db():

    with sqlite3.connect(DB_PATH) as c:
        c.execute("""
            CREATE TABLE IF NOT EXISTS expenses(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                subcategory TEXT DEFAULT '',
                note TEXT DEFAULT ''
            )
        """)

init_db()

@mcp.tool()
def add_expense(date: str, amount: float, category: str, subcategory: str = '', note: str = ''):
    """Add a new expense to the database"""
    with sqlite3.connect(DB_PATH) as c:
        cur = c.execute(
            "INSERT INTO expenses (date, amount, category, subcategory, note) VALUES (?, ?, ?, ?, ?)",
            (date, amount, category, subcategory, note),
        )
    return {"status": "ok", "id": cur.lastrowid}


@mcp.tool()
def list_expenses(start_date: str, end_date: str):
    """List all the expenses in the inclusive date range"""
    with sqlite3.connect(DB_PATH) as c:
        cur = c.execute(
            """
            SELECT id, date, amount, category, subcategory, note
            FROM expenses WHERE date BETWEEN ? AND ?
            ORDER BY ID
            """,
            (start_date, end_date)
        )
        cols = [d[0] for d in cur.description]
        return [dict(zip(cols, r)) for r in cur.fetchall()]


@mcp.tool()
def summarise(start_date: str, end_date: str, category: tuple[str,...] = ()):
    """Summarise total_amount spent according to a list of categories within the inclusive date range"""
    with sqlite3.connect(DB_PATH) as c:
        query = """
                SELECT category, SUM(amount)
                FROM expenses WHERE date BETWEEN
                ? AND ?
                """
        
        params = [start_date, end_date]

        if category:
            placeholders = ",".join("?" for _ in category)
            query += f" AND category IN ({placeholders})"
            params.extend(category)

        query += " GROUP BY category ORDER BY category"

        cur = c.execute(query, params)
        cols = [d[0] for d in cur.description]
        return [dict(zip(cols, r)) for r in cur.fetchall()]


@mcp.tool()
def list_categories():
    """List all the distinct categories of expenses in database"""
    with sqlite3.connect(DB_PATH) as c:
        cur = c.execute(
            """
            SELECT DISTINCT category FROM expenses
            ORDER BY category
            """
        )
        cols = [d[0] for d in cur.description]
        return [dict(zip(cols, r)) for r in cur.fetchall()]


@mcp.resource("expense://categories", mime_type="application/json")
def categories():

    with open(CATEGORIES_PATH,"r") as f:
        return f.read()


if __name__ == "__main__":
    mcp.run()