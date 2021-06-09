# Product Requirements Document (PRD)

**Project Title:** Day 030 - AI Mock Data Generator
**Category:** Python - AI-Assisted OS & File Automation
**Target Audience:** QA Testers, Database Admins, Frontend Developers.

## 1. Executive Summary & Objective
The "AI Mock Data Generator" creates highly realistic, context-aware dummy data for testing environments. Instead of relying on generic libraries like `Faker` which just output random names and addresses, this tool uses an LLM to generate interrelated data (e.g., an eCommerce dataset where the `purchase_amount` actually makes sense for the `item_purchased`).

## 2. Core Features & Capabilities
- **Schema Parsing:** Accepts a JSON Schema or raw SQL CREATE TABLE statement to understand the required fields.
- **Contextual Generation:** Uses OpenAI to generate rows. If the context is "Healthcare", it generates realistic patient records, ICD-10 codes, and doctor notes.
- **Format Export:** Outputs the generated data as CSV, JSON, or raw SQL `INSERT` statements.
- **Volume Scaling:** Generates a base set of rules via AI, and then uses localized Python logic to scale it to 10,000+ rows rapidly to avoid API token limits.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Procedural data generation.
- **Argument Parsing:** `argparse`.
- **Dependencies:** `python-dotenv`, `openai`, `pandas` (for CSV export).

### 3.1 Required Directory Structure
```text
Day_030_AI_Mock_Data_Generator/
├── Day_030_AI_Mock_Data_Generator_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── schema_parser.py
│   ├── ai_generator.py
│   └── exporter.py
└── tests/
    ├── __init__.py
    └── test_generator.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Testing Tool" style. Emphasizes realistic testing scenarios.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Init mock data generator`.
  - **Commit 2:** Message: `Add schema parsing and AI context generation`.
  - **Commit 3:** Message: `Add scaling logic to handle 10k+ rows locally`.
  - **Commit 4:** Message: `Add SQL and CSV export options`.

## 5. Security & Edge Cases
- **Data Leakage:** Ensure the AI does not hallucinate and output real, scraped PII data. The prompt must explicitly instruct the LLM to strictly generate *fictional* data.
