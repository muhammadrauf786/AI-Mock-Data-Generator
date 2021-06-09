import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from schema_parser import parse_sql_create_table
from ai_generator import scale_mock_data

def test_parse_sql_create_table():
    sql = "CREATE TABLE users (id INT PRIMARY KEY, username VARCHAR(50), age INTEGER);"
    schema = parse_sql_create_table(sql)
    
    assert len(schema) == 2
    assert "username" in schema
    assert "age" in schema
    assert schema["username"] == "VARCHAR(50)"
    assert schema["age"] == "INTEGER"

def test_scale_mock_data():
    samples = [{"name": "Alice", "score": 10}, {"name": "Bob", "score": 20}]
    scaled = scale_mock_data(samples, 5)
    
    assert len(scaled) == 5
    assert scaled[0]["name"] == "Alice"
    assert scaled[1]["name"] == "Bob"
