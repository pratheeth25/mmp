import pandas as pd
import pytest
from etl.transform import clean_and_transform, EXPECTED_COLUMNS

@pytest.fixture
def sample_raw_data():
    """Fixture providing sample raw dataframe for transformation tests."""
    data = {
        "Campaign_ID": ["C1", "C2", "C2", "C3", "C4"],
        "Company": ["A", "B", "B", "C", "D"],
        "Campaign_Type": ["Email", "Social", "Social", "Email", "SEO"],
        "Target_Audience": ["GenZ", "GenX", "GenX", "Millennials", "GenZ"],
        "Duration": [30, 15, 15, 10, None], # Missing value here
        "Channel_Used": ["Web", "App", "App", "Web", "App"],
        "Conversion_Rate": ["0.05", "0.10", "0.10", "invalid", "0.08"], # Invalid datatype
        "Acquisition_Cost": ["$1,000.50", "$500", "$500", "$2,000", "$300.75"],
        "ROI": [1.5, 2.0, 2.0, 1.1, 3.5],
        "Location": ["NY", "CA", "CA", "TX", "FL"],
        "Language": ["EN", "EN", "EN", "ES", "EN"],
        "Clicks": [1000, 5000, 5000, 200, 1500],
        "Impressions": [10000, 50000, 50000, 2000, 15000],
        "Engagement_Score": [8.5, 9.2, 9.2, 7.1, 8.8],
        "Customer_Segment": ["Premium", "Standard", "Standard", "Premium", "Standard"],
        "Date": ["2026-01-01", "2026-01-02", "2026-01-02", "invalid_date", "2026-01-04"]
    }
    return pd.DataFrame(data)

def test_transform_duplicate_removal(sample_raw_data):
    """Test that duplicate rows are successfully removed."""
    assert len(sample_raw_data) == 5
    clean_df = clean_and_transform(sample_raw_data)
    assert len(clean_df[clean_df["Campaign_ID"] == "C2"]) <= 1

def test_transform_missing_value_handling(sample_raw_data):
    """Test that rows with missing values are dropped."""
    clean_df = clean_and_transform(sample_raw_data)
    assert "C4" not in clean_df["Campaign_ID"].values
    assert clean_df.isnull().sum().sum() == 0

def test_transform_acquisition_cost_conversion(sample_raw_data):
    """Test that $ and commas are removed and the column is a float."""
    clean_df = clean_and_transform(sample_raw_data)
    assert pd.api.types.is_float_dtype(clean_df["Acquisition_Cost"])
    assert clean_df.loc[clean_df["Campaign_ID"] == "C1", "Acquisition_Cost"].iloc[0] == 1000.50

def test_transform_date_conversion(sample_raw_data):
    """Test that the Date column is converted to datetime objects."""
    clean_df = clean_and_transform(sample_raw_data)
    assert pd.api.types.is_datetime64_any_dtype(clean_df["Date"])

def test_transform_conversion_calculation(sample_raw_data):
    """Test that the derived Conversions column is Clicks * Conversion_Rate."""
    clean_df = clean_and_transform(sample_raw_data)
    c1_row = clean_df[clean_df["Campaign_ID"] == "C1"].iloc[0]
    expected_conversions = int(round(c1_row["Clicks"] * c1_row["Conversion_Rate"]))
    assert c1_row["Conversions"] == expected_conversions

def test_transform_invalid_datatypes(sample_raw_data):
    """Test that invalid datatypes (like string in float column) are handled without crashing."""
    clean_df = clean_and_transform(sample_raw_data)
    assert "C3" not in clean_df["Campaign_ID"].values
