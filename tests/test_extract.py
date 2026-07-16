import pandas as pd
import pytest
from etl.extract import extract_data
import os

def test_extract_csv_exists(tmp_path):
    """Test successful extraction when CSV exists and is valid."""
    file_path = tmp_path / "valid.csv"
    df = pd.DataFrame({"col1": [1, 2], "col2": [3, 4]})
    df.to_csv(file_path, index=False)
    
    extracted_df = extract_data(str(file_path))
    assert extracted_df is not None
    assert len(extracted_df) == 2
    assert "col1" in extracted_df.columns

def test_extract_empty_csv(tmp_path):
    """Test extraction handles an empty CSV without crashing."""
    file_path = tmp_path / "empty.csv"
    file_path.write_text("")  # Create empty file
    
    extracted_df = extract_data(str(file_path))
    assert extracted_df is None

def test_extract_invalid_csv(tmp_path):
    """Test extraction fails gracefully when the file path is invalid or missing."""
    invalid_path = tmp_path / "does_not_exist.csv"
    extracted_df = extract_data(str(invalid_path))
    assert extracted_df is None
