"""Synthetic requirements-to-test traceability example."""
def validate(requirements, tests):
    known = set(requirements)
    covered = set()
    identifiers = set()
    errors = []
    for case in tests:
        identifier = case.get("id")
        if not identifier or identifier in identifiers:
            errors.append("missing or duplicate test ID")
        identifiers.add(identifier)
        req = case.get("requirement")
        if req not in known:
            errors.append("unknown requirement")
        else:
            covered.add(req)
        if not case.get("expected"):
            errors.append("missing expected result")
        if case.get("status") != "NOT_EXECUTED":
            errors.append("execution evidence required")
    if known - covered:
        errors.append("uncovered requirements")
    return errors
