import os
from datetime import datetime


def generate_report(analysis_result: dict, output_path: str) -> None:
    """
    Generates a report in a .txt file with the analysis results.
    """

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(output_path, mode="w", encoding="utf-8") as file:
        file.write("CSV Data Analysis Report\n")
        file.write("=" * 40 + "\n")
        file.write(f"Generated on: {timestamp}\n")

        for column, stats in analysis_result.items():
            file.write("\n")
            file.write(f"Column: {column}\n")
            file.write("-" * 40 + "\n")

            for key, value in stats.items():
                file.write(f"{key.capitalize():<10}: {value:.2f}\n")

