#!/usr/bin/env python3
"""Generate synthetic student CSV data for testing.

Produces a CSV file with fake student records so that real PII
is never used when testing data-processing tools.
"""

import argparse
import csv
import random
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

DUPLICATE_TYPE_WEIGHTS = OrderedDict([
    ("exact_email", 0.30),
    ("near_email", 0.30),
    ("shared_phone", 0.20),
    ("shared_address", 0.20),
])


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
    parser.add_argument(
        "-d", "--duplicate-clusters",
        type=int,
        default=0,
        help="Number of duplicate/suspicious student clusters to inject (default: 0)",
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


def mutate_email(fake, email):
    """Return a near-duplicate of *email* that is visually similar but distinct."""
    local, domain = email.split("@")
    strategy = fake.random_element(elements=OrderedDict([
        ("insert_digits", 0.25),
        ("add_suffix", 0.25),
        ("dot_variation", 0.20),
        ("swap_parts", 0.15),
        ("typo_domain", 0.15),
    ]))

    if strategy == "insert_digits":
        digits = str(fake.random_int(min=1, max=999))
        pos = max(1, len(local) // 2)
        local = local[:pos] + digits + local[pos:]

    elif strategy == "add_suffix":
        local = local + str(fake.random_int(min=1, max=99))

    elif strategy == "dot_variation":
        if "." in local:
            local = local.replace(".", "", 1)
        elif len(local) > 2:
            pos = max(1, len(local) // 2)
            local = local[:pos] + "." + local[pos:]

    elif strategy == "swap_parts":
        if "." in local:
            parts = local.split(".", 1)
            local = parts[1] + "." + parts[0]
        else:
            local = local + str(fake.random_int(min=1, max=99))

    elif strategy == "typo_domain":
        typos = {
            "gmail.com": "gmial.com",
            "yahoo.com": "yaho.com",
            "hotmail.com": "hotmal.com",
        }
        domain = typos.get(domain, domain.replace(".", "", 1) if domain.count(".") > 1 else "typo" + domain)

    return f"{local}@{domain}"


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


def make_duplicate(fake, source, dup_type):
    """Generate a new student that shares data with *source* based on *dup_type*."""
    dup = generate_student(fake)

    if dup_type == "exact_email":
        dup["email_1"] = source["email_1"]

    elif dup_type == "near_email":
        if source["email_1"]:
            dup["email_1"] = mutate_email(fake, source["email_1"])

    elif dup_type == "shared_phone":
        dup["phone_1"] = source["phone_1"]

    elif dup_type == "shared_address":
        if fake.boolean():
            # Copy into preferred address
            dup["Preferred Address"] = source["Preferred Address"]
            dup["Preferred City"] = source["Preferred City"]
            dup["Preferred State"] = source["Preferred State"]
            dup["Preferred Zip"] = source["Preferred Zip"]
        else:
            # Copy into first mailing address slot
            dup["Mailing Address_1"] = source["Preferred Address"]
            dup["Mailing City_1"] = source["Preferred City"]
            dup["Mailing State_1"] = source["Preferred State"]
            dup["Mailing Zip Code_1"] = source["Preferred Zip"]

    return dup


def generate_duplicate_clusters(fake, students, num_clusters):
    """Create *num_clusters* groups of duplicate students based on existing records."""
    duplicates = []
    sources = [fake.random_element(elements=students) for _ in range(num_clusters)]

    for source in sources:
        dup_type = fake.random_element(elements=DUPLICATE_TYPE_WEIGHTS)
        # 80% chance of 1 duplicate, 20% chance of 2
        count = 2 if fake.boolean(chance_of_getting_true=20) else 1
        for _ in range(count):
            duplicates.append(make_duplicate(fake, source, dup_type))

    return duplicates


def main():
    args = parse_args()
    fake = Faker()

    if args.seed is not None:
        Faker.seed(args.seed)
        random.seed(args.seed)

    students = [generate_student(fake) for _ in range(args.num_rows)]

    if args.duplicate_clusters > 0:
        duplicates = generate_duplicate_clusters(
            fake, students, args.duplicate_clusters
        )
        students.extend(duplicates)
        random.shuffle(students)

    with open(args.output, "w", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=HEADERS)
        writer.writeheader()
        for student in students:
            writer.writerow(student)

    num_dupes = len(students) - args.num_rows
    if num_dupes:
        print(
            f"Generated {len(students)} student records "
            f"({args.num_rows} normal, {num_dupes} duplicates) "
            f"in {args.output}"
        )
    else:
        print(f"Generated {args.num_rows} student records in {args.output}")


if __name__ == "__main__":
    main()
