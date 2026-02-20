#!/usr/bin/env python3
"""Generate synthetic student CSV data for testing.

Produces a CSV file with fake student records so that real PII
is never used when testing data-processing tools.
"""

import argparse
import csv
import sys
from collections import OrderedDict

from faker import Faker

HEADERS = (
    "PERSON",
    "First Name",
    "Last Name",
    "Preferred Address",
    "Preferred City",
    "Preferred State",
    "Preferred Zip",
    "Financial Aid Award",
    "Financial Aid Award Amount",
    "email_1", "email_2", "email_3", "email_4", "email_5",
    "phone_1", "phone_2", "phone_3", "phone_4", "phone_5",
    "Mailing Address_1", "Mailing City_1", "Mailing State_1", "Mailing Zip Code_1",
    "Mailing Address_2", "Mailing City_2", "Mailing State_2", "Mailing Zip Code_2",
    "Mailing Address_3", "Mailing City_3", "Mailing State_3", "Mailing Zip Code_3",
)

AWARD_TYPES = [
    "Pell Grant",
    "Federal Supplemental Educational Opportunity Grant",
    "Federal Work-Study",
    "Direct Subsidized Loan",
    "Direct Unsubsidized Loan",
    "Direct PLUS Loan",
    "Institutional Scholarship",
    "Merit Scholarship",
    "Need-Based Grant",
    "State Grant",
    "Athletic Scholarship",
    "Academic Excellence Award",
    "Community Service Scholarship",
    "TEACH Grant",
]


def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate synthetic student CSV data for testing."
    )
    parser.add_argument(
        "-n", "--num-rows",
        type=int,
        default=100,
        help="Number of student records to generate (default: 100)",
    )
    parser.add_argument(
        "-o", "--output",
        type=str,
        default="students.csv",
        help="Output CSV file path (default: students.csv)",
    )
    parser.add_argument(
        "-s", "--seed",
        type=int,
        default=None,
        help="Random seed for reproducible output",
    )
    return parser.parse_args()


def generate_emails(fake):
    """Return a list of exactly 5 email strings (unfilled slots are empty)."""
    count = fake.random_element(elements=OrderedDict([
        (1, 0.35),
        (2, 0.40),
        (3, 0.15),
        (4, 0.07),
        (5, 0.03),
    ]))
    emails = []
    for i in range(count):
        if i == 0:
            emails.append(fake.email())
        else:
            emails.append(fake.free_email() if fake.boolean() else fake.email())
    emails.extend([""] * (5 - len(emails)))
    return emails


def generate_phones(fake):
    """Return a list of exactly 5 phone strings (unfilled slots are empty)."""
    count = fake.random_element(elements=OrderedDict([
        (1, 0.45),
        (2, 0.35),
        (3, 0.13),
        (4, 0.05),
        (5, 0.02),
    ]))
    phones = [fake.phone_number() for _ in range(count)]
    phones.extend([""] * (5 - len(phones)))
    return phones


def generate_mailing_addresses(fake):
    """Return a flat list of exactly 12 strings (3 addresses x 4 fields)."""
    count = fake.random_element(elements=OrderedDict([
        (1, 0.60),
        (2, 0.30),
        (3, 0.10),
    ]))
    fields = []
    for _ in range(count):
        fields.extend([
            fake.street_address(),
            fake.city(),
            fake.state_abbr(),
            fake.zipcode(),
        ])
    fields.extend([""] * (12 - len(fields)))
    return fields


def generate_student(fake):
    """Generate a single synthetic student record as a dict."""
    if fake.boolean(chance_of_getting_true=80):
        award = fake.random_element(AWARD_TYPES)
        amount = f"{fake.pyfloat(min_value=500, max_value=25000, right_digits=2):.2f}"
    else:
        award = ""
        amount = ""

    emails = generate_emails(fake)
    phones = generate_phones(fake)
    mailing = generate_mailing_addresses(fake)

    return {
        "PERSON": fake.numerify("#######"),
        "First Name": fake.first_name(),
        "Last Name": fake.last_name(),
        "Preferred Address": fake.street_address(),
        "Preferred City": fake.city(),
        "Preferred State": fake.state_abbr(),
        "Preferred Zip": fake.zipcode(),
        "Financial Aid Award": award,
        "Financial Aid Award Amount": amount,
        "email_1": emails[0],
        "email_2": emails[1],
        "email_3": emails[2],
        "email_4": emails[3],
        "email_5": emails[4],
        "phone_1": phones[0],
        "phone_2": phones[1],
        "phone_3": phones[2],
        "phone_4": phones[3],
        "phone_5": phones[4],
        "Mailing Address_1": mailing[0],
        "Mailing City_1": mailing[1],
        "Mailing State_1": mailing[2],
        "Mailing Zip Code_1": mailing[3],
        "Mailing Address_2": mailing[4],
        "Mailing City_2": mailing[5],
        "Mailing State_2": mailing[6],
        "Mailing Zip Code_2": mailing[7],
        "Mailing Address_3": mailing[8],
        "Mailing City_3": mailing[9],
        "Mailing State_3": mailing[10],
        "Mailing Zip Code_3": mailing[11],
    }


def main():
    args = parse_args()
    fake = Faker()

    if args.seed is not None:
        Faker.seed(args.seed)

    with open(args.output, "w", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=HEADERS)
        writer.writeheader()
        for _ in range(args.num_rows):
            writer.writerow(generate_student(fake))

    print(f"Generated {args.num_rows} student records in {args.output}")


if __name__ == "__main__":
    main()
