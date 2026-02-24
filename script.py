import argparse as arg
import csv
from tabulate import tabulate


parser = arg.ArgumentParser(description="Script")
parser.add_argument("--files", nargs="+", help="CSV-files")
parser.add_argument("--report", nargs="+", help="Reports")


def grouped_by_countries_value_is_gdp(files):
    countries = {}

    for file in files:
        with open(file, mode="r", newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            next(reader, None)

            for row in reader:
                if row[0] not in countries:
                    countries[row[0]] = []
                countries[row[0]].append(int(row[2]))

    return countries


def calc_average_gdp(countries):
    res = {}

    for country, value in countries.items():
        total = 0
        for elem in value:
            total += elem
        res[country] = total / len(value)

    return dict(
        sorted(res.items(), key=lambda item: item[1], reverse=True)
    )


def average_gdp(files):
    countries = grouped_by_countries_value_is_gdp(files)

    res_sorted = calc_average_gdp(countries)

    headers = ["Страна", "Средний ВВП"]
    table_data = [[k, f"{v:.2f}"] for k, v in res_sorted.items()]

    return headers, table_data


available_reports = {
    "average_gdp": average_gdp,
}


def main():
    args = parser.parse_args()

    for report in args.report:
        if report in available_reports:
            headers, table_data = available_reports[report](args.files)

            print(
                tabulate(
                    table_data,
                    headers=headers,
                    tablefmt="grid",
                    stralign="center",
                    disable_numparse=True,
                )
            )
        else:
            print("Отчёта с таким названием нету!")


if __name__ == "__main__":
    main()