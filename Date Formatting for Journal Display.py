from datetime import datetime

def format_submission_date(date_str: str) -> dict:
    parsed_date = datetime.strptime(date_str, "%Y-%m-%d")
    display_str = parsed_date.strftime("%B %d, %Y")
    days_since = (datetime.now() - parsed_date).days
    return {"iso": date_str, "display": display_str, "days_since": days_since}

if __name__ == "__main__":
    print(format_submission_date("2026-05-29"))
