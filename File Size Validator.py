import os

def validate_file_size(filepath: str, max_mb: float) -> dict:
    try:
        size_bytes = os.path.getsize(filepath)
    except FileNotFoundError:
        size_bytes = 0
    size_mb = size_bytes / (1024 * 1024)
    is_valid = size_mb <= max_mb
    return {"bytes": size_bytes, "mb": size_mb, "valid": is_valid, "limit_mb": max_mb}

if __name__ == "__main__":
    with open("paper.pdf", "wb") as f:
        f.write(b"%PDF-1.4 ... artificial content ...")
    print(validate_file_size("paper.pdf", 20))
