import pandas as pd
from config.logger import get_logger

logger = get_logger(__name__)

EXPECTED_COLUMNS = [
    "Campaign_ID", "Company", "Campaign_Type", "Target_Audience",
    "Duration", "Channel_Used", "Conversion_Rate", "Acquisition_Cost",
    "ROI", "Location", "Language", "Clicks", "Impressions",
    "Engagement_Score", "Customer_Segment", "Date"
]

def _clean_acquisition_cost(series: pd.Series) -> pd.Series:
    return (
        series
        .astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        .astype(float)
    )

def _create_conversions(df: pd.DataFrame) -> pd.Series:
    return (df["Clicks"] * df["Conversion_Rate"]).round().astype(int)

def clean_and_transform(df: pd.DataFrame) -> pd.DataFrame:
    
    missing_cols = set(EXPECTED_COLUMNS) - set(df.columns)
    if missing_cols:
        logger.warning(f"Missing expected columns: {missing_cols}")

    initial_rows = len(df)
    df = df.drop_duplicates()
    dropped = initial_rows - len(df)
    if dropped > 0:
        logger.info(f"Removed {dropped} duplicate rows")

    missing_values = df.isnull().sum().sum()
    if missing_values > 0:
        logger.info(f"Handled missing values. Dropping incomplete rows.")
        df = df.dropna()

    try:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        df["Acquisition_Cost"] = _clean_acquisition_cost(df["Acquisition_Cost"])
        df["Conversion_Rate"] = df["Conversion_Rate"].astype(float)
        df["Conversions"] = _create_conversions(df)
    except Exception as e:
        logger.error(f"Unexpected exception during transformation: {e}")
        
    return df

if __name__ == "__main__":
    from extract import extract_data

    raw_df = extract_data("../data/marketing_campaign_dataset.csv")
    if raw_df is not None:
        clean_df = clean_and_transform(raw_df)
