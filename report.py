# report.py
import csv
from datetime import date

def save_report(product_name, results, summary):
    filename = f"{product_name.replace(' ', '_')}_fssai_report.csv"

    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["FSSAI Label Check Report"])
        writer.writerow(["Product", product_name])
        writer.writerow(["Date", str(date.today())])
        writer.writerow([])
        writer.writerow(["Ingredient", "Status", "Category", "Limit", "Risk"])

        for r in results:
            writer.writerow([
                r["ingredient"],
                r["status"],
                r["category"],
                r["limit"],
                r["risk"]
            ])

        writer.writerow([])
        writer.writerow(["SUMMARY"])
        for status, count in summary.items():
            writer.writerow([status, count])

    print(f"\nReport saved as: {filename}")