"""Example module for the demo package."""

import csv

from .logger_config import logger


def hello_world(message):
    """Example function to say Hello world with a message."""
    logger.debug("This is DEBUG level log message")
    logger.info("This is INFO level log message")
    logger.warning("This is WARN level log message")
    logger.error("This is ERROR level log message")
    return f"Hello world!: {message}"


def calculate_mean(input_file):
    """Calculate mean daily count for each device."""
    devices = {}

    with open(input_file, newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)

        columns = set(reader.fieldnames or [])
        required_columns = {"device", "daily_count"}
        missing_columns = required_columns - columns

        if missing_columns:
            raise ValueError(
                f"Missing required columns: {', '.join(sorted(missing_columns))}"
            )

        has_date = "date" in columns

        for row_number, row in enumerate(reader, start=1):
            device = row["device"]
            day = row["date"] if has_date else row_number

            try:
                count = float(row["daily_count"])
            except (ValueError, TypeError) as exc:
                raise ValueError(f"Invalid daily_count: {row['daily_count']}") from exc

            daily_totals = devices.setdefault(device, {})
            daily_totals[day] = daily_totals.get(day, 0) + count

    return {
        device: sum(daily_totals.values()) / len(daily_totals)
        for device, daily_totals in devices.items()
    }
