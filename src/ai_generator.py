"""
Day 030 - AI Mock Data Generator
src/ai_generator.py

Queries OpenAI to generate sample mock records, then scales them to high volumes.
"""

import os
import sys
import json
import random
import openai
from dotenv import load_dotenv

load_dotenv()

def generate_mock_samples(schema: dict, context: str, count: int = 10) -> list:
    """Queries OpenAI to generate 'count' highly realistic fictional rows matching schema."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        print("Error: OPENAI_API_KEY not set.")
        sys.exit(1)
        
    client = openai.OpenAI(api_key=key)
    
    system_prompt = (
        f"You are a test database engineer. The domain context is: {context}.\n"
        "Generate realistic mock data matching the schema definition.\n"
        "Rules:\n"
        "1. Strictly generate FICTIONAL records. Do not output real PII.\n"
        "2. Interrelate the fields. E.g. purchase amount should match the items.\n"
        "3. Return a JSON object with a single key 'records' holding an array of objects."
    )
    
    user_prompt = f"SCHEMA:\n{json.dumps(schema, indent=2)}\n\nGenerate exactly {count} records."
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            response_format={"type": "json_object"}
        )
        res_data = json.loads(response.choices[0].message.content.strip())
        return res_data.get("records", [])
    except Exception as e:
        print(f"Error calling OpenAI API: {e}")
        return []

def scale_mock_data(samples: list, target_count: int) -> list:
    """
    Scales the sample set to target_count using random sampling and minor mutation 
    to avoid API limits.
    """
    if not samples:
        return []
        
    scaled_data = []
    
    # Pre-populate with base samples
    scaled_data.extend(samples)
    
    if target_count <= len(samples):
        return scaled_data[:target_count]
        
    # We mutate slightly by swapping or augmenting elements to make it look unique
    while len(scaled_data) < target_count:
        base = random.choice(samples)
        new_row = base.copy()
        
        # Simple mutations for common field patterns to prevent pure duplicates
        for key, val in new_row.items():
            if isinstance(val, (int, float)):
                # Adjust numeric fields slightly (-5% to +5%)
                multiplier = random.uniform(0.95, 1.05)
                new_row[key] = type(val)(val * multiplier)
            elif isinstance(val, str):
                # If it looks like an ID, randomize index
                if "id" in key.lower():
                    new_row[key] = f"{val}_{random.randint(1000, 9999)}"
                    
        scaled_data.append(new_row)
        
    return scaled_data
