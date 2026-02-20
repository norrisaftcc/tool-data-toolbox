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
```

### Options

| Flag | Description | Default |
|---|---|---|
| `-n`, `--num-rows` | Number of student records to generate | 100 |
| `-o`, `--output` | Output CSV file path | `students.csv` |
| `-s`, `--seed` | Random seed for reproducible output | None |

### Output Format

The CSV matches the standard student data export format with 31 columns including
PERSON ID, name, preferred address, financial aid, up to 5 emails, up to 5 phones,
and up to 3 mailing addresses. Multi-value fields are variably populated to
simulate realistic data density.
