import pandas as pd
from sqlalchemy import create_engine
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def load_ticker(ticker, db_path="stocks.db"):
    engine = create_engine(f"sqlite+pysqlite:///{db_path}")
    df = pd.read_sql(
        "SELECT * FROM prices WHERE ticker = :ticker ORDER BY date",
        engine,
        params={"ticker": ticker}
    )
    return df

if __name__ == "__main__":
    load_ticker("AAPL").head()