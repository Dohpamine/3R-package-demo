"""Example module for the demo package"""

import csv

from .logger_config import logger


def hello_world(message):
    """Example function to say Hello world with a message"""
    logger.debug("This is DEBUG level log message")
    logger.info("This is INFO level log message")
    logger.warning("This is WARN level log message")
    logger.error("This is ERROR level log message")
    return f"Hello world!: {message}"


def calculate_mean(input_file):
    """Calculate mean daily count for each device."""
    devices = {}

    with open(input_file, newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            device = row["device"]
            count = float(row["daily_count"])

            devices.setdefault(device, []).append(count)

    return {
        device: sum(values) / len(values)
        for device, values in devices.items()
    }
