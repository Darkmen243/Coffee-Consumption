import argparse
import sys

from csv_reader import read_csv_files
from reports.median_coffee import MedianCoffeeReport

reports = {
    "median-coffee": MedianCoffeeReport,
}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--files", nargs="+", required=True)
    parser.add_argument("--report", required=True)
    args = parser.parse_args()

    report_class = reports.get(args.report)

    if not report_class:
        print(f"Unknown report: {args.report}")
        sys.exit(1)

    try:    
        data = read_csv_files(args.files)
    except FileNotFoundError as e:
        print(f"File error: {e}")
        sys.exit(1)

    report = report_class(data)
    result = report.build()
    report.print(result)

if __name__ == "__main__":
    main()
