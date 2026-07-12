def is_valid_doi(doi: str) -> bool:
    parts = doi.split("/")
    return len(parts) >= 2 and parts[0].startswith("10.")

def format_doi_url(doi: str) -> str:
    return f"https://doi.org{doi}"

if __name__ == "__main__":
    doi_str = "10.66432/71cdsb14"
    print(is_valid_doi(doi_str))
    print(format_doi_url(doi_str))
