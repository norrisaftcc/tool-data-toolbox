# tool-data-toolbox
sandbox/toolbox to play with data

## Synthetic Student CSV Generator

Generates a CSV file of synthetic (fake) student records for testing tools
where using real student PII is not appropriate.

### Setup

```bash
pip install -r requirements.txt
```

### Usage

```bash
# Generate 100 records (default) to students.csv
python generate_students.py

# Generate 500 records to a specific file
python generate_students.py -n 500 -o test_data.csv

# Generate reproducible output with a seed
python generate_students.py -n 200 -s 42 -o reproducible.csv

# Inject 10 clusters of duplicate/suspicious students among 100 normal ones
python generate_students.py -n 100 -d 10 -o suspicious.csv
```

### Options

| Flag | Description | Default |
|---|---|---|
| `-n`, `--num-rows` | Number of student records to generate | 100 |
| `-o`, `--output` | Output CSV file path | `students.csv` |
| `-s`, `--seed` | Random seed for reproducible output | None |
| `-d`, `--duplicate-clusters` | Number of duplicate/suspicious student clusters to inject | 0 |

### Duplicate / Suspicious Data

When `-d` is used, the generator creates clusters of students that share data with
existing records. Each cluster randomly uses one of these duplicate strategies:

- **Exact email**: two students share the same email address
- **Near email**: two students have visually similar emails (e.g. `johnsmith@gmail.com` vs `john123smith@gmail.com`)
- **Shared phone**: two students share the same phone number
- **Shared address**: two students share a preferred or mailing address

Duplicate records are shuffled among normal records so they are not grouped together.
The total row count is additive: `-n 100 -d 10` produces ~110–120 rows.

### Output Format

The CSV matches the standard student data export format with 31 columns including
PERSON ID, name, preferred address, financial aid, up to 5 emails, up to 5 phones,
and up to 3 mailing addresses. Multi-value fields are variably populated to
simulate realistic data density.
