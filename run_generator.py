
# Reuse the test-generation function from the application service.
from app.services.test_generator import generate_test_cases
from app.services.quality_validator import validate_suite

# Store the product requirement exactly as text for the AI to analyse.
requirement = """
As a registered user, I want to log in using my email
address and password so that I can access my account.

The system should:
- Accept valid registered email and password.
- Reject invalid credentials.
- Display validation for empty fields.
- Provide a Forgot Password option.
"""
requested_count = 10
try:
    # Ask the service to generate the requested number of test cases.
    result = generate_test_cases(
        requirement=requirement,
        count=10
    )

    # Print a short description of the feature before its test cases.
    print("\nREQUIREMENT SUMMARY")
    print(result.requirement_summary)

    # Print a heading so each generated test is easy to find.
    print("\nGENERATED TEST CASES")

    # Visit one test case at a time and print its details.
    for test_case in result.test_cases:

        print("\n--------------------------------")
        print("ID:", test_case.test_case_id)
        print("Title:", test_case.title)
        print("Type:", test_case.test_type)
        print("Classification:", test_case.classification)
        print("Priority:", test_case.priority)

        print("\nSteps:")

        # Visit every step in the current test case and print it.
        for step in test_case.steps:
            print(step.step_number, step.action)
            print("Expected:", step.expected_result)

        print("\nOverall Expected Result:")
        print(test_case.expected_result)

    # Print areas covered by the test suite for quick review.
    print("\nCOVERAGE NOTES:")
    for note in result.coverage_notes:
        print("-", note)

    # Print details that the requirement does not answer clearly.
    print("\nOPEN QUESTIONS:")
    for question in result.open_questions:
        print("-", question)

except Exception as error:
    # Display a useful message when model generation or output handling fails.
    print("Test generation failed:", error)

# Validate generated suite
issues = validate_suite(
    result,
    requested_count=10
)

print("\nQUALITY VALIDATION")
print("==================")

if issues:
    for issue in issues:
        print(f"WARNING: {issue}")
else:
    print("All deterministic quality checks passed.")