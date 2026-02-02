import csv


def load_csv(file_path: str, delimiter: str = ",") -> list[dict]:
    """
    Loads a CSV file and returns the data as a list of dictionaries.

    :param file_path: CSV file path
    :param delimiter: CSV separator (default: ',')
    :return: List of CSV rows as dictionaries.
    """

    try:
        with open(file_path, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file, delimiter=delimiter)

            if not reader.fieldnames:
                raise ValueError("The CSV file does not have a header.")

            data = []
            for row in reader:
                if any(row.values()):
                    data.append(row)

            if not data:
                raise ValueError("The CSV file is empty.")

            return data

    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {file_path}")

    except csv.Error:
        raise ValueError("Error reading CSV file. Check the format.")
