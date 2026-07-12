def check_plagiarism_threshold(similarity_score: float, exclude_references: bool) -> dict:
    LIMIT = 19.0
    passes_threshold = similarity_score <= LIMIT
    action = "Proceed to editorial review queue" if passes_threshold else "Return to author for revision"
    return {"score": similarity_score, "limit": LIMIT, "passes": passes_threshold, "action": action}

if __name__ == "__main__":
    print(check_plagiarism_threshold(22.5, True))
