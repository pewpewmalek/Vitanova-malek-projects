import uuid

def generate_submission_id(year: int, sequence: int) -> str:
    uuid_fragment = uuid.uuid4().hex[:4]
    seq_str = str(sequence).zfill(4)
    return f"VNIAS-{year}-{seq_str}-{uuid_fragment}"

if __name__ == "__main__":
    print(generate_submission_id(2026, 42))
