import pandas as pd
import pytest
from unittest.mock import patch, MagicMock
from etl.load import load_to_postgres

@pytest.fixture
def dummy_dataframe():
    """Fixture providing a dummy dataframe for loading."""
    return pd.DataFrame({"col1": [1, 2], "col2": ["A", "B"]})

@patch("etl.load.create_engine")
def test_load_database_connection_success(mock_create_engine, dummy_dataframe):
    """Test successful database connection verification (SELECT 1)."""
    mock_engine = MagicMock()
    mock_conn = MagicMock()
    mock_create_engine.return_value = mock_engine
    mock_engine.connect.return_value.__enter__.return_value = mock_conn
    mock_conn.execute.return_value.scalar.return_value = 2 # Mock row count
    
    result = load_to_postgres(dummy_dataframe, "sqlite:///:memory:")
    
    assert mock_engine.connect.called
    assert result is True

@patch("etl.load.create_engine")
def test_load_successful_insertion(mock_create_engine, dummy_dataframe):
    """Test that df.to_sql is called correctly for insertion and table creation."""
    mock_engine = MagicMock()
    mock_create_engine.return_value = mock_engine
    
    with patch.object(pd.DataFrame, 'to_sql') as mock_to_sql:
        result = load_to_postgres(dummy_dataframe, "sqlite:///:memory:", table_name="test_table")
        
        mock_to_sql.assert_called_once_with(
            "test_table", mock_engine, if_exists="replace", index=False, method="multi", chunksize=5000
        )
        assert result is True

@patch("etl.load.create_engine")
def test_load_connection_failure(mock_create_engine, dummy_dataframe):
    """Test that connection failure is caught and handled gracefully."""
    mock_create_engine.side_effect = Exception("Connection Refused")
    
    result = load_to_postgres(dummy_dataframe, "postgresql://fake:fake@localhost/fake")
    
    assert result is False
