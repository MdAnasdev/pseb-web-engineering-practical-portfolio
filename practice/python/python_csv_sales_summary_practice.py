"""Python csv practice: summarise sales by region.

Uses csv.DictReader over an in-memory CSV string (io.StringIO), so the
example runs anywhere without needing an external file. The same code
works with a real file by opening it and passing the file object instead.
"""

import csv
import io
from collections import defaultdict

CSV_DATA = """region,product,sales
West,Pen,120
East,Pen,80
West,Book,200
South,Book,150
East,Notebook,60
"""


def summarise_by_region(csv_text):
    totals = defaultdict(float)
    counts = defaultdict(int)
    reader = csv.DictReader(io.StringIO(csv_text))
    for row in reader:
        region = row["region"]
        totals[region] += float(row["sales"])
        counts[region] += 1
    return totals, counts


def main():
    totals, counts = summarise_by_region(CSV_DATA)
    for region in sorted(totals):
        print(f"{region}: {counts[region]} orders, total sales {totals[region]:.2f}")
    print(f"Grand total: {sum(totals.values()):.2f}")


if __name__ == "__main__":
    main()
