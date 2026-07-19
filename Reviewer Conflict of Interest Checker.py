def check_conflict(
    reviewer_email: str,
    author_emails: list[str],
    reviewer_affiliation: str,
    author_affiliations: list[str],
) -> dict:
    """Detects potential conflicts between reviewers and manuscript authors."""
    reasons = []

    # Extract domains by splitting on '@'
    reviewer_domain = reviewer_email.split("@")[-1].lower()
    author_domains = {email.split("@")[-1].lower() for email in author_emails}

    # Check for shared email domain
    if reviewer_domain in author_domains:
        reasons.append(f"Shared email domain: {reviewer_domain}")

    # Normalize affiliations to lowercase for comparison
    rev_aff_lower = reviewer_affiliation.strip().lower()
    auth_affs_lower = {aff.strip().lower() for aff in author_affiliations}

    # Check for shared affiliation
    if rev_aff_lower in auth_affs_lower:
        # Find the original case matching affiliation to display in reasons
        matched_aff = next(
            aff
            for aff in author_affiliations
            if aff.strip().lower() == rev_aff_lower
        )
        reasons.append(f"Shared affiliation: {matched_aff}")

    has_conflict = len(reasons) > 0

    return {"has_conflict": has_conflict, "reasons": reasons}
