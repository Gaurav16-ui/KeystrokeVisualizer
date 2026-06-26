"""
utils.py
Utility Functions for Keystroke Event Visualizer
"""

import os
import logging
from datetime import datetime

from settings import (
    LOG_FOLDER,
    LOG_FILE,
    DATE_FORMAT
)

# -----------------------------
# Create Log Directory
# -----------------------------

os.makedirs(
    LOG_FOLDER,
    exist_ok=True
)

# -----------------------------
# Configure Logging
# -----------------------------

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

# -----------------------------
# Timestamp
# -----------------------------

def get_timestamp():

    return datetime.now().strftime(
        DATE_FORMAT
    )

# -----------------------------
# Logging Functions
# -----------------------------

def log_info(message):

    logging.info(message)

def log_warning(message):

    logging.warning(message)

def log_error(message):

    logging.error(message)

def log_exception(error):

    logging.exception(str(error))

# -----------------------------
# Event Formatter
# -----------------------------

def format_event(key_name):

    return (
        f"[{get_timestamp()}] "
        f"Key Pressed: {key_name}"
    )

# -----------------------------
# Statistics Helpers
# -----------------------------

def calculate_statistics(records):

    stats = {}

    for row in records:

        key_name = row[1]

        if key_name not in stats:
            stats[key_name] = 0

        stats[key_name] += 1

    return stats

# -----------------------------
# Most Pressed Key
# -----------------------------

def get_most_pressed_key(records):

    stats = calculate_statistics(
        records
    )

    if not stats:
        return None

    return max(
        stats,
        key=stats.get
    )

# -----------------------------
# File Size Utility
# -----------------------------

def get_file_size(filepath):

    try:

        size = os.path.getsize(
            filepath
        )

        return round(
            size / 1024,
            2
        )

    except:
        return 0

# -----------------------------
# Ensure Directory Exists
# -----------------------------

def create_directory(path):

    os.makedirs(
        path,
        exist_ok=True
    )

# -----------------------------
# Test Module
# -----------------------------

if __name__ == "__main__":

    print("Testing Utils")

    print(
        get_timestamp()
    )

    print(
        format_event("A")
    )

    sample_data = [
        (
            1,
            "A",
            "2026-01-01"
        ),
        (
            2,
            "A",
            "2026-01-01"
        ),
        (
            3,
            "B",
            "2026-01-01"
        )
    ]

    print(
        calculate_statistics(
            sample_data
        )
    )

    print(
        "Most Pressed:",
        get_most_pressed_key(
            sample_data
        )
    )

    log_info(
        "Utils Test Successful"
    )