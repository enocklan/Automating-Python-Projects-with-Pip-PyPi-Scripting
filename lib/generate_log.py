
from datetime import datetime


def generate_log(log_data):
    """
    Generate a timestamped log file and write entries into it.

    Args:
        log_data (list): A list of log entries.

    Returns:
        str: The name of the generated log file.

    Raises:
        ValueError: If log_data is not a list.
    """

    # Validate input
    if not isinstance(log_data, list):
        raise ValueError("log_data must be a list")

    # Generate filename using today's date
    today = datetime.now().strftime("%Y%m%d")
    filename = f"log_{today}.txt"

    # Write log entries to the file
    with open(filename, "w", encoding="utf-8") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

    return filename
