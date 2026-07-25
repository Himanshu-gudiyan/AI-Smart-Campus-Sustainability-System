import re

RATE_PER_UNIT = 8.0
CO2_PER_KWH = 0.82


def extract_number(text):

    match = re.search(r"(\d+(\.\d+)?)", text)

    if match:
        return float(match.group())

    return 0


def calculate_report(ai_response):

    report = {

        "daily_units": 0,
        "monthly_units": 0,
        "monthly_bill": 0,
        "carbon": 0,
        "score": 85

    }

    try:

        lines = ai_response.split("\n")

        for line in lines:

            line = line.lower()

            if "daily electricity" in line:

                report["daily_units"] = extract_number(line)

        report["monthly_units"] = round(
            report["daily_units"] * 30,
            2
        )

        report["monthly_bill"] = round(
            report["monthly_units"] * RATE_PER_UNIT,
            2
        )

        report["carbon"] = round(
            report["monthly_units"] * CO2_PER_KWH,
            2
        )

        report["score"] = max(
            50,
            100 - int(report["monthly_units"] / 5)
        )

    except Exception:
        pass

    return report