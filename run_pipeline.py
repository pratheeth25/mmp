import os
import sys
import time
from dotenv import load_dotenv
from etl.extract import extract_data
from etl.transform import clean_and_transform
from etl.load import load_to_postgres
from config.logger import get_logger

logger = get_logger(__name__)

load_dotenv()

DATA_FILE = os.getenv("CSV_PATH", "data/marketing_campaign_dataset.csv")
TABLE_NAME = "marketing_campaigns"

def run_pipeline() -> bool:
    logger.info("ETL Started")
    start_time = time.time()
    
    logger.info("Dataset loaded")
    raw_df = extract_data(DATA_FILE)
    if raw_df is None:
        logger.error("Unexpected exceptions during pipeline execution: extraction failed")
        return False

    clean_df = clean_and_transform(raw_df)

    db_uri = os.getenv("DB_URI")
    if not db_uri:
        logger.error("Pipeline aborted — DB_URI not set in .env")
        return False

    success = load_to_postgres(clean_df, db_uri, table_name=TABLE_NAME)

    if success:
        logger.info("ETL Completed Successfully")
    else:
        logger.error("ETL failed during load phase")

    end_time = time.time()
    logger.info(f"ETL execution time: {round(end_time - start_time, 2)} seconds")
    return success

if __name__ == "__main__":
    success = run_pipeline()
    sys.exit(0 if success else 1)
