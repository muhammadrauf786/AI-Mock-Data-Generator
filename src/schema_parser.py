"""
Day 030 - AI Mock Data Generator
src/schema_parser.py

Parses JSON Schema or raw SQL CREATE TABLE statements.
"""

import json
import re
from pathlib import Path
from typing import List, Dict

def parse_sql_create_table(sql: str) -> Dict[str, str]:
    """
    Very basic SQL DDL parser to extract column names and raw types.
    """
    schema = {}
    # Clean SQL comments and newlines
    sql_clean = re.sub(r"--.*", "", sql)
    sql_clean = re.sub(r"\s+", " ", sql_clean)
    
    # Extract columns inside CREATE TABLE (...)
    match = re.search(r"CREATE\s+TABLE\s+\w+\s*\((.*)\)", sql_clean, re.IGNORECASE)
    if match:
        body = match.group(1)
        # Split on commas that are not inside parentheses
        parts = re.split(r",(?![^\(]*\))", body)
        for part in parts:
            part = part.strip()
            if not part:
                continue
            words = part.split()
            if len(words) >= 2:
                col_name = words[0].replace('"', '').replace('`', '').strip()
                col_type = words[1].upper()
                # Skip keywords like PRIMARY, CONSTRAINT, FOREIGN
                if col_name in ("PRIMARY", "KEY", "CONSTRAINT", "FOREIGN", "UNIQUE"):
                    continue
                schema[col_name] = col_type
                
    return schema

def parse_schema_file(file_path: Path) -> Dict[str, str]:
    """Reads schema file and calls SQL or JSON parser."""
    content = file_path.read_text(encoding="utf-8").strip()
    
    if file_path.suffix.lower() == ".json":
        try:
            data = json.loads(content)
            # Parse JSON Schema structure
            properties = data.get("properties", {})
            schema = {}
            for k, v in properties.items():
                schema[k] = v.get("type", "string")
            return schema
        except json.JSONDecodeError:
            pass
            
    # Try parsing as SQL CREATE TABLE
    return parse_sql_create_table(content)
