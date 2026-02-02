from loader import load_csv
from analyzer import analyze
from report import generate_report


def print_results(results: dict) -> None:
    print("\n📊 CSV Analysis")
    print("=" * 40)

    for column, stats in results.items():
        print(f"\nColumn: {column}")
        print("-" * 40)

        for key, value in stats.items():
            print(f"{key.capitalize():<10}: {value:.2f}")


def main():
    file_path = "data/sample.csv"
    report_path = "reports/analysis_report.txt"

    try:
        data = load_csv(file_path)
        results = analyze(data)

        print_results(results)
        generate_report(results, report_path)

        print(f"\n📄 Report generated on: {report_path}")

    except Exception as error:
        print(f"❌ Error: {error}")


if __name__ == "__main__":
    main()
