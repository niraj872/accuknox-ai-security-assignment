# Assumptions and limitations

## Task 1
The prompt does not specify a books API, so Open Library Search API is used. Only the first author and first publication year are stored. Missing values are stored as NULL. Duplicate title/author/year rows are ignored.

## Task 2
No student-score API URL or schema was provided, so this project includes a small local FastAPI endpoint (`GET /students`) serving reproducible sample data. A simple unweighted arithmetic mean is used; scores are assumed to be percentages from 0 to 100. The chart is saved as PNG.

## Task 3
CSV headers must be `name,email`. Emails are lowercased and checked with a basic format rule. Invalid rows and duplicate email addresses are skipped and counted.

## Quality and security
HTTP requests use timeouts and `raise_for_status()`. SQL uses parameterized statements. SQLite connections use context managers. Email validation is syntactic only; this is an assessment exercise, not a production identity system.
