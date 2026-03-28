import csv

FILE = "data/complaints.csv"

def generate_id():

    try:
        with open(FILE, "r") as f:
            rows = list(csv.reader(f))
            number = len(rows)
    except:
        number = 0

    number += 1
    return f"CMP-{number:04d}"