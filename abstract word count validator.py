def validate_abstract(text: str) -> dict:
    word_count = len(text.split())
    is_valid = 200 <= word_count <= 300
    message = "Abstract length is acceptable" if is_valid else "Abstract must be between 200 and 300 words"
    return {"word_count": word_count, "valid": is_valid, "message": message}

if __name__ == "__main__":
    print(validate_abstract("word " * 250))
