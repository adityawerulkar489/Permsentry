
import argparse
from pathlib import Path

from report import load_results
from report import print_cli_report
from report import generate_html_report


# Get the folder where main.py is located
BASE_DIR = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(
        description="PermSentry Audit Tool"
    )

    parser.add_argument(
        "--input",
        default=str(BASE_DIR / "sample_results.json"),
        help="Input JSON file"
    )

    parser.add_argument(
        "--output",
        default=str(BASE_DIR / "reports" / "audit_report.html"),
        help="Output HTML report"
    )

    args = parser.parse_args()

    # Load JSON results
    data = load_results(args.input)

    if data is None:
        return

    # Display CLI report
    print_cli_report(data)

    # Generate HTML report
    generate_html_report(
        data,
        Path(args.output)
    )


if __name__ == "__main__":
    main()
