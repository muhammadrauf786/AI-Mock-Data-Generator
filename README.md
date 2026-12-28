# AI Mock Data Generator: Schema to Test Rows, Honest Limits

A small Python sketch that reads a JSON Schema or SQL CREATE TABLE file, asks a language model for up to ten fictional sample rows, scales them locally by copying and nudging, and exports JSON, CSV or SQL INSERT statements.

Write-up with honest limits: https://muhammadrauf.com/ai-mock-data-generator-schema-test-data/

## Honest scope

- Credit: fictional data instruction, interrelated fields prompt, JSON mode, temperature 0.7, honest exit when no samples arrive, single quote escaping in SQL values.
- The schema loses its rules at the door. JSON Schema keeps only property names and type words: required, format, enum, range, length, nesting and additional properties rules are dropped, verified. Flat JSON returns empty, malformed JSON returns empty, a string property crashes, all verified. SQL parsing is regex and comma splitting: IF NOT EXISTS, schema qualified and quoted tables return empty, decimal precision truncates at the comma, a second table pollutes the first, all verified.
- Ten rows become clones. Scaling copies samples, nudges numbers by up to five percent, and suffixes fields whose names contain id. Verified: same name, email and date in every row, a field named valid suffixes because it contains id, integer id and quantity truncate to zero, prices gain long decimal tails, booleans never vary, nested values are shared between copies. No seed, uniqueness, distribution, date spread or foreign key handling.
- Fictional is a prompt, not a check. Reply never validated: wrong types, negative price, realistic email, extra fields, string records and non object rows accepted, verified. Count unchecked, context interpolated into the system prompt, verified injection. No timeout, retry, cost ceiling or dataset provenance.
- Export writes first. SQL columns come from the first row: extra fields dropped, missing fields crash, both verified. Table and column names unquoted, table name flows from the schema filename, booleans and nan or infinity written bare, verified. CSV formula injection not neutralised, silent overwrite, output folder not created.
- The parser test asserts two fields where the code returns three, verified, so it fails as committed. Ignore rule had a leading space and did not ignore the key file, fixed in this release. README and licence were empty.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-Mock-Data-Generator.git
cd AI-Mock-Data-Generator
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY and a schema file, then:
python -m src.exporter schema.sql --count 1000 --context eCommerce --format sql
```

Treat output as demo screen filler, not seed data, until validation and uniqueness exist. Do not use generated rows as evidence that real personal data is absent.

## Testing

Checked 28 December 2026. All four Python files compile. Parser, scaling, exporter and generator executed directly with stubbed dependencies, verifying schema rule loss, empty parses, truncated types, clone behaviour, context injection, unvalidated replies, unchecked counts and SQL export defects. Existing test suite not run, pytest and model libraries not installed, and its parser expectation disagrees with the code. No live model call made.

## Build order

1. Real SQL and JSON Schema parsing with constraints kept.
2. Validate every row, enforce count, drop or repair bad rows with a report.
3. Enforce fictional data with reserved domains and a personal data scan.
4. Fence context as data, bound count, timeout and cost.
5. Seeded scaling with uniqueness, distributions and relationships.
6. Safe export: quoted identifiers, dialect literals, transaction, CSV formula neutralising.
7. Atomic writes, example schemas, provenance, offline tests.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep schema fidelity, fictional data checks and honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
