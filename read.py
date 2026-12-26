import csv

units = {"voltage": "V", "current": "A", "temperature": "C"}

with open("practice-data.csv") as f, \
     open("output.csv", "w", newline="") as out:

    writer = csv.writer(out)
    writer.writerow(["sample_id", "sensor", "unit", "result"])

    for row in csv.DictReader(f):
        try:
            value = float(row["value"])
            limit = float(row["threshold"])

            if value > limit:
                result = "Too high"
            else:
                result = "OK"

        except ValueError:
            result = "Missing or wrong data"

        unit = units.get(row["sensor"], "unknown")

        writer.writerow([
            row["sample_id"],
            row["sensor"],
            unit,
            result
        ])

        print(row["sample_id"], row["sensor"], unit, result)