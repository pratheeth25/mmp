import pandas as pd
from typing import Optional
from pathlib import Path
from config.logger import get_logger
import time

logger = get_logger(__name__)

def extract_data(file_path: str) -> Optional[pd.DataFrame]:
    path = Path(file_path)
    if not path.exists():
        logger.error(f"File not found: {path.resolve()}")
        return None

    try:
        df = pd.read_csv(path)
        logger.info(f"Extracted {len(df)} rows")
        return df
    except pd.errors.EmptyDataError:
        logger.error("File is empty")
        return None
    except Exception as e:
        logger.error(f"Unexpected exception during extraction: {e}")
        return None

if __name__ == "__main__":
    raw_data = extract_data("../data/marketing_campaign_dataset.csv")
    if raw_data is not None:
        print(raw_data.head())
