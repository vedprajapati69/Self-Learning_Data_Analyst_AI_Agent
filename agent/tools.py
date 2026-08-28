from sqlalchemy import create_engine, text


engine = create_engine(
    "sqlite:///database/sales.db"
)


def execute_sql(query):

    try:

        with engine.connect() as connection:

            result = connection.execute(
                text(query)
            )

            rows = result.fetchall()

            columns = list(result.keys())

            return {
                "columns": columns,
                "rows": [
                    list(row)
                    for row in rows
                ]
            }

    except Exception as e:

        return {
            "error": str(e)
        }