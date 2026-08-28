from sqlalchemy import create_engine, text


engine = create_engine(
    "sqlite:///database/sales.db"
)


query = """
SELECT product, SUM(revenue) AS total_revenue
FROM sales
GROUP BY product
ORDER BY total_revenue DESC
LIMIT 5;
"""


with engine.connect() as connection:

    result = connection.execute(
        text(query)
    )

    for row in result:

        print(row)