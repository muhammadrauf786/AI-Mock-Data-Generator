"""
Day 030 - AI Mock Data Generator
src/exporter.py

Handles output formats (CSV, JSON, SQL inserts) and runs the main CLI program.
"""

import sys
import argparse
import json
from pathlib import Path
import pandas as pd

from .schema_parser import parse_schema_file
from .ai_generator import generate_mock_samples, scale_mock_data

def export_to_sql(records: list, table_name: str) -> str:
    """Generates SQL INSERT statements for records."""
    if not records:
        return ""
        
    lines = []
    cols = list(records[0].keys())
    col_str = ", ".join(cols)
    
    for row in records:
        vals = []
        for col in cols:
            val = row[col]
            if val is None:
                vals.append("NULL")
            elif isinstance(val, (int, float)):
                vals.append(str(val))
            else:
                # Escape single quotes
                escaped_val = str(val).replace("'", "''")
                vals.append(f"'{escaped_val}'")
        val_str = ", ".join(vals)
        lines.append(f"INSERT INTO {table_name} ({col_str}) VALUES ({val_str});")
        
    return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser(description="AI Mock Data Generator")
    parser.add_argument("schema", type=Path, help="Schema file (.json or .sql DDL).")
    parser.add_argument("--count", "-n", type=int, default=100, help="Number of records to generate.")
    parser.add_argument("--context", "-c", default="eCommerce", help="Context/Domain for realistic generation.")
    parser.add_argument("--format", "-f", default="json", choices=["json", "csv", "sql"], help="Output format.")
    parser.add_argument("--output", "-o", type=Path, help="Output file path.")
    
    args = parser.parse_args()
    
    if not args.schema.exists():
        print(f"❌ Schema file not found: {args.schema}")
        sys.exit(1)
        
    print(f"📂 Parsing schema from {args.schema.name}...")
    schema = parse_schema_file(args.schema)
    
    if not schema:
        print("❌ Error: Failed to extract fields/types from schema.")
        sys.exit(1)
        
    print(f"✅ Extracted schema: {schema}")
    
    # We query OpenAI for up to 10 rows
    sample_count = min(args.count, 10)
    print(f"🤖 Generating {sample_count} sample records via AI...")
    samples = generate_mock_samples(schema, args.context, sample_count)
    
    if not samples:
        print("❌ Failed to generate base samples.")
        sys.exit(1)
        
    print(f"📈 Scaling to target count: {args.count} rows locally...")
    all_records = scale_mock_data(samples, args.count)
    
    # Export
    out_path = args.output if args.output else args.schema.with_name(f"mock_data_{args.context.lower()}.{args.format}")
    
    try:
        if args.format == "json":
            out_path.write_text(json.dumps(all_records, indent=2, ensure_ascii=False), encoding="utf-8")
        elif args.format == "csv":
            df = pd.DataFrame(all_records)
            df.to_csv(out_path, index=False)
        elif args.format == "sql":
            table_name = args.schema.stem
            sql_inserts = export_to_sql(all_records, table_name)
            out_path.write_text(sql_inserts, encoding="utf-8")
            
        print(f"🎉 Fictional data successfully saved to: {out_path}")
    except Exception as e:
        print(f"❌ Export failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
