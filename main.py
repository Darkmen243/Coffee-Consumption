import argparse
import sys

from csv_reader import read_csv_files

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--files", nargs="+", required=True)
    args = parser.parse_args()

    try:
        data = read_csv_files(args.files)
        print(f"{args.files} was read correctly.")
    except FileNotFoundError as e:
        print(f"File error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
