
''' Quality validator for test case suites '''
from app.services.schemas import TestCaseSuite


def validate_suite(suite: TestCaseSuite,
                   requested_count:int) -> list[str]: # -> is the return type hint

    issues = []

    # 1. Check requested count
    if len(suite.test_cases) != requested_count:
        issues.append(f"Expected {requested_count} test cases, but found {len(suite.test_cases)}")

    # 2. Check for duplicate test case names
    ids=[tc.test_case_id.strip().lower() for tc in suite.test_cases]
    if len(ids) != len(set(ids)):
        issues.append("Duplicate test case names found")

    # 3. Check for duplicate titles
    titles=[tc.title.strip().lower() for tc in suite.test_cases]
    if len(titles) !=len (set(titles)):
        issues.append("Duplicate test case titles found")

    # 4. Check scenario classification coverage
    classifications = {tc.classification for tc in suite.test_cases
    }

    for category in ['positive', 'negative', 'boundary']:
        if category not in classifications:
            issues.append(f"Missing test case classification: {category}")

    return issues