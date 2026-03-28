import pandas as pd

FILE = "data/complaints.csv"


def complaint_stats():

    df = pd.read_csv(FILE, header=None)

    df.columns = [
        "id","name","tg","stylus","category",
        "priority","status","message","time"
    ]

    top_categories = df["category"].value_counts().head(3)

    top_priority = df["priority"].value_counts().head(3)

    return top_categories, top_priority