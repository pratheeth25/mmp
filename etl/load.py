import pandas as pd
from sqlalchemy import create_engine, text
from config.logger import get_logger

logger = get_logger(__name__)

def load_to_postgres(df: pd.DataFrame, db_uri: str, table_name: str = "marketing_campaigns") -> bool:
    try:
        engine = create_engine(db_uri)

        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        logger.info("Database connection success")

        df.to_sql(table_name, engine, if_exists="replace", index=False, method="multi", chunksize=5000)

        with engine.connect() as conn:
            result = conn.execute(text(f"SELECT COUNT(*) FROM {table_name}"))
            row_count = result.scalar()
            
        logger.info(f"Loaded {row_count} rows into PostgreSQL")
        return True

    except Exception as e:
        logger.error(f"Database connection failure: {e}")
        return False
