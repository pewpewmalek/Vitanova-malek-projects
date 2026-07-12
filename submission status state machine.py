from enum import Enum

class ManuscriptStatus(str, Enum):
    SUBMITTED = "submitted"
    UNDER_REVIEW = "under_review"
    REVISION_REQUIRED = "revision_required"
    REVISED = "revised"
    ACCEPTED = "accepted"
    IN_PRODUCTION = "in_production"
    PUBLISHED = "published"
    REJECTED = "rejected"

TRANSITIONS = {
    ManuscriptStatus.SUBMITTED: [ManuscriptStatus.UNDER_REVIEW, ManuscriptStatus.REJECTED],
    ManuscriptStatus.UNDER_REVIEW: [ManuscriptStatus.REVISION_REQUIRED, ManuscriptStatus.ACCEPTED, ManuscriptStatus.REJECTED],
    ManuscriptStatus.REVISION_REQUIRED: [ManuscriptStatus.REVISED, ManuscriptStatus.REJECTED],
    ManuscriptStatus.REVISED: [ManuscriptStatus.UNDER_REVIEW, ManuscriptStatus.ACCEPTED, ManuscriptStatus.REJECTED],
    ManuscriptStatus.ACCEPTED: [ManuscriptStatus.IN_PRODUCTION],
    ManuscriptStatus.IN_PRODUCTION: [ManuscriptStatus.PUBLISHED],
    ManuscriptStatus.PUBLISHED: [],
    ManuscriptStatus.REJECTED: []
}

def can_transition(current: str, next_state: str) -> bool:
    try:
        curr_enum = ManuscriptStatus(current)
        next_enum = ManuscriptStatus(next_state)
        return next_enum in TRANSITIONS[curr_enum]
    except ValueError:
        return False

if __name__ == "__main__":
    print(can_transition("under_review", "accepted"))
    print(can_transition("submitted", "published"))
