import re

def is_valid_orcid(orcid: str) -> bool:
    orcid_pattern = r"^\d{4}-\d{4}-\d{4}-\d{3}[0-9X]$"
    return bool(re.match(orcid_pattern, orcid))

if __name__ == "__main__":
    print(is_valid_orcid("0000-0002-1825-0097"))
    print(is_valid_orcid("1234-ABCD"))
