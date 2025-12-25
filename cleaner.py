import csv
from pathlib import Path

csv_path = Path("data/clients.csv")
output_dir = Path("output")
output_dir.mkdir(exist_ok=True)

cleaned_rows = []
seen_emails = set()
total_rows = 0
removed_empty = 0
removed_duplicates = 0

with open(csv_path, newline="", encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)
    fieldnames = reader.fieldnames

    for row in reader:
        total_rows += 1
        email = row["email"].strip()

        if not email:
            removed_empty += 1
            continue

        if email in seen_emails:
            removed_duplicates += 1
            continue

        seen_emails.add(email)
        cleaned_rows.append(row)

cleaned_csv_path = output_dir / "cleaned_clients.csv"
with open(cleaned_csv_path, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(cleaned_rows)

report_path = output_dir / "report.txt"
with open(report_path, "w", encoding="utf-8") as report:
    report.write("CSV CLEANING REPORT\n")
    report.write("-------------------\n")
    report.write(f"Lignes totales : {total_rows}\n")
    report.write(f"Lignes conservées : {len(cleaned_rows)}\n")
    report.write(f"Lignes supprimées (email vide) : {removed_empty}\n")
    report.write(f"Lignes supprimées (doublons) : {removed_duplicates}\n")

print("Nettoyage terminé")
print(f"CSV généré : {cleaned_csv_path}")
print(f"Rapport généré : {report_path}")
