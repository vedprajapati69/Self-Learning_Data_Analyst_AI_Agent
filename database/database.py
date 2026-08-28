import pandas as pd
from sqlalchemy import create_engine


def create_database():

    # Read CSV
    df = pd.read_csv("data/sales.csv")

    # Create SQLite database
    engine = create_engine(
        "sqlite:///database/sales.db"
    )

    # Store dataframe as SQL table
    df.to_sql(
        "sales",
        engine,
        if_exists="replace",
        index=False
    )

    print("Database created successfully!")


if __name__ == "__main__":
    create_database()