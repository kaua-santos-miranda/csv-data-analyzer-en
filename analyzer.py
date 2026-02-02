from statistics import mean, median, stdev
from typing import Dict, List


def _to_float(values: List[str]) -> List[float]:
    """
    Converts a list of strings to float, ignoring invalid values.
    """
    numbers = []
    for value in values:
        try:
            numbers.append(float(value))
        except (ValueError, TypeError):
            continue
    return numbers


def analyze(data: List[Dict[str, str]]) -> Dict[str, Dict[str, float]]:
    """
    Analyzes numeric columns in a CSV file and returns basic statistics.

    :param data: List of CSV rows as dictionaries.
    :return: Statistics by column
    """

    if not data:
        raise ValueError("There is no data for analysis.")

    analysis_result = {}

    columns = data[0].keys()

    for column in columns:
        column_values = [row.get(column) for row in data]
        numeric_values = _to_float(column_values)

        if len(numeric_values) < 2:
            continue

        stats = {
            "min": min(numeric_values),
            "max": max(numeric_values),
            "mean": mean(numeric_values),
            "median": median(numeric_values),
        }

        if len(numeric_values) > 2:
            stats["stdev"] = stdev(numeric_values)

        analysis_result[column] = stats

    if not analysis_result:
        raise ValueError("No numeric column found.")

    return analysis_result
