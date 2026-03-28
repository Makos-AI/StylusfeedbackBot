import csv
from datetime import datetime
from services.complaint_id import generate_id

USER_FILE = "data/users.csv"
COMPLAINT_FILE = "data/complaints.csv"


def save_user(name, tg_username, tg_id, stylus):

    with open(USER_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([tg_id, name, tg_username, stylus])


def get_user(tg_id):

    try:
        with open(USER_FILE, "r", encoding="utf-8") as f:

            reader = csv.reader(f)

            for row in reader:

                if str(row[0]) == str(tg_id):

                    return {
                        "name": row[1],
                        "username": row[2],
                        "stylus": row[3]
                    }

    except FileNotFoundError:
        return None

    return None


def save_complaint(name, tg_username, stylus, message, classification, priority):

    cid = generate_id()

    with open(COMPLAINT_FILE, "a", newline="", encoding="utf-8") as f:

        writer = csv.writer(f)

        writer.writerow([
            cid,
            name,
            tg_username,
            stylus,
            classification,
            priority,
            "OPEN",
            message,
            datetime.now()
        ])

    return cid


def get_complaint(cid):

    with open(COMPLAINT_FILE, "r", encoding="utf-8") as f:

        reader = csv.reader(f)

        for row in reader:

            if row[0] == cid:

                return {
                    "id": row[0],
                    "name": row[1],
                    "classification": row[4],
                    "priority": row[5],
                    "status": row[6],
                    "message": row[7]
                }

    return None


def update_status(cid, new_status):

    rows = []

    with open(COMPLAINT_FILE, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        rows = list(reader)

    for row in rows:
        if row[0] == cid:
            row[6] = new_status

    with open(COMPLAINT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(rows)