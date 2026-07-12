def validate_keywords(keywords: list[str]) -> dict:
    cleaned = sorted(list(set(kw.strip().lower() for kw in keywords if kw.strip())))
    count = len(cleaned)
    is_valid = 4 <= count <= 6
    message = "Acceptable keyword count" if is_valid else "Minimum 4 keywords required"
    return {"valid": is_valid, "keywords": cleaned, "count": count, "message": message}

if __name__ == "__main__":
    print(validate_keywords([' Genetics ', 'CRISPR', 'genomics', 'genetics']))
