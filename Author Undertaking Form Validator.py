import os
from pathlib import Path


def validate_undertaking_form(file_path: str) -> dict:
    """Validates that an author undertaking form PDF is a valid, non-empty submission."""
    path = Path(file_path)

    # 1. Check if the file physically exists
    exists = path.exists() and path.is_file()

    # 2. Check for .pdf extension (case-insensitive)
    is_pdf = path.suffix.lower() == ".pdf" if exists else False

    # 3. Check if the file is greater than 0 bytes
    try:
        file_size = os.path.getsize(path) if exists else 0
    except OSError:
        file_size = 0

    not_empty = file_size > 0

    # 4. Check if the file size is smaller than 5 MB (5 * 1024 * 1024 bytes)
    max_size_bytes = 5 * 1024 * 1024
    within_size_limit = file_size < max_size_bytes if exists else False

    # Boolean aggregation: all individual checks must pass
    valid = all([exists, is_pdf, not_empty, within_size_limit])

    result = {
        "exists": exists,
        "is_pdf": is_pdf,
        "not_empty": not_empty,
        "within_size_limit": within_size_limit,
        "valid": valid,
    }

    # If any check fails, append a helpful error message context
    if not valid:
        errors = []
        if not exists:
            errors.append("File does not exist.")
        if exists and not is_pdf:
            errors.append("File is not a PDF.")
        if exists and not not_empty:
            errors.append("File is empty (0 bytes).")
        if exists and not within_size_limit:
            errors.append("File exceeds the 5 MB limit.")

        result["message"] = " Validation failed: " + " ".join(errors)

    return result
