"""
report_generator.py
Generate CSV and Text Reports
for Keystroke Event Visualizer
"""

import csv
import os
from datetime import datetime

from database import (
    get_all_keystrokes,
    get_total_keystrokes
)

REPORT_FOLDER = "reports"

os.makedirs(
    REPORT_FOLDER,
    exist_ok=True
)


def generate_timestamp():

    return datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )


def export_csv():

    data = get_all_keystrokes()

    filename = (
        f"{REPORT_FOLDER}/"
        f"keystrokes_"
        f"{generate_timestamp()}.csv"
    )

    with open(
        filename,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "ID",
            "Key",
            "Timestamp"
        ])

        for row in data:
            writer.writerow(row)

    return filename


def export_text_report():

    data = get_all_keystrokes()

    filename = (
        f"{REPORT_FOLDER}/"
        f"report_"
        f"{generate_timestamp()}.txt"
    )

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            "=" * 60 + "\n"
        )

        file.write(
            "KEYSTROKE EVENT VISUALIZER REPORT\n"
        )

        file.write(
            "=" * 60 + "\n\n"
        )

        file.write(
            f"Generated: "
            f"{datetime.now()}\n"
        )

        file.write(
            f"Total Events: "
            f"{get_total_keystrokes()}\n\n"
        )

        file.write(
            "RECORDED EVENTS\n"
        )

        file.write(
            "-" * 60 + "\n"
        )

        for row in data:

            file.write(
                f"ID: {row[0]} | "
                f"Key: {row[1]} | "
                f"Time: {row[2]}\n"
            )

        file.write("\n")
        file.write("=" * 60)

    return filename


def generate_summary():

    data = get_all_keystrokes()

    summary = {}

    for row in data:

        key_name = row[1]

        if key_name not in summary:
            summary[key_name] = 0

        summary[key_name] += 1

    return summary


if __name__ == "__main__":

    csv_file = export_csv()

    txt_file = export_text_report()

    print(
        "CSV Exported:",
        csv_file
    )

    print(
        "TXT Exported:",
        txt_file
    )

    print(
        "Summary:"
    )

    print(
        generate_summary()
    )