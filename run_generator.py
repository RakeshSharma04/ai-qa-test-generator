
from app.services.test_generator import generate_test_cases


requirement = """
As a registered user, I want to log in using my email
address and password so that I can access my account.

The system should:
- Accept valid registered email and password.
- Reject invalid credentials.
- Display validation for empty fields.
- Provide a Forgot Password option.
"""

try:

    result = generate_test_cases(
        requirement=requirement,
        count=10
    )

    print("\nREQUIREMENT SUMMARY")
    print(result.requirement_summary)

    print("\nGENERATED TEST CASES")

    for test_case in result.test_cases:

        print("\n--------------------------------")
        print("ID:", test_case.test_case_id)
        print("Title:", test_case.title)
        print("Type:", test_case.test_type)
        print("Classification:", test_case.classification)
        print("Priority:", test_case.priority)

        print("\nSteps:")

        for step in test_case.steps:
            print(step.step_number, step.action)
            print("Expected:", step.expected_result)

        print("\nOverall Expected Result:")
        print(test_case.expected_result)

    print("\nCOVERAGE NOTES:")
    for note in result.coverage_notes:
        print("-", note)

    print("\nOPEN QUESTIONS:")
    for question in result.open_questions:
        print("-", question)

except Exception as error:
    print("Test generation failed:", error)
