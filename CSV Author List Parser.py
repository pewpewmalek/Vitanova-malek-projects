import csv
import io

def parse_author_csv(filepath_or_content: str) -> list[dict]:
    authors = []
    corresponding_count = 0
    
    if "\n" in filepath_or_content or "," in filepath_or_content:
        f = io.StringIO(filepath_or_content.strip())
    else:
        f = open(filepath_or_content, mode="r", encoding="utf-8")
        
    reader = csv.DictReader(f)
    for row in reader:
        cleaned_row = {k.strip(): v.strip() if v else "" for k, v in row.items()}
        is_corr = cleaned_row.get("is_corresponding", "").lower() in ["true", "1", "yes"]
        cleaned_row["is_corresponding"] = is_corr
        if is_corr:
            corresponding_count += 1
        authors.append(cleaned_row)
        
    if f.__class__ == open.__class__:
        f.close()
        
    if corresponding_count != 1:
        raise ValueError("Exactly one corresponding author required")
        
    return authors

if __name__ == "__main__":
    csv_data = "name,email,affiliation,orcid,is_corresponding\nJohn Doe,john@test.com,VNIAS,0000-0002-1825-0097,True"
    print(parse_author_csv(csv_data))
