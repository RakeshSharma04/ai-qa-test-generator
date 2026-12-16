
# pytest discovers test_ functions and provides assertion and fixture support.
import pytest
# ValidationError tells us exactly which Pydantic rules rejected input data.
from pydantic import ValidationError

# Import the complete response model under test.
# Alias the model so pytest does not mistake it for a test class.
from app.services.schemas import TestCaseSuite as _TestCaseSuite


def test_valid_test_case_suite():
    # Build a complete valid suite to confirm normal data is accepted.
    data = {
        "requirement_summary": "Registered users can log in.",
        "test_cases": [
            {
                "test_case_id": "TC_001",
                "title": "Login with valid credentials",
                "objective": "Verify successful user login.",
                "test_type": "functional",
                "classification": "positive",
                "priority": "high",
                "preconditions": [
                    "User is registered"
                ],
                "steps": [
                    {
                        "step_number": 1,
                        "action": "Enter valid email",
                        "expected_result": "Email is accepted"
                    },
                    {
                        "step_number": 2,
                        "action": "Enter valid password",
                        "expected_result": "Password is accepted"
                    }
                ],
                "expected_result": "User successfully logs in.",
                "assumptions": []
            }
        ],
        "coverage_notes": ["Positive login covered"],
        "open_questions": []
    }

    # Convert the dictionary through Pydantic before inspecting it.
    result = _TestCaseSuite.model_validate(data)

    assert len(result.test_cases) == 1  # Confirm exactly one test case was retained.
    assert result.test_cases[0].priority == "high"  # Confirm allowed priority values remain accessible.


def test_invalid_priority():
    # Use a priority outside the Literal choices to test rejection.
    data = {
        "requirement_summary": "Registered users can log in.",
        "test_cases": [
            {
                "test_case_id": "TC_001",
                "title": "Login with valid credentials",
                "objective": "Verify successful user login.",
                "test_type": "functional",
                "classification": "positive",
                "priority": "urgent",
                "steps": [
                    {
                        "step_number": 1,
                        "action": "Enter email",
                        "expected_result": "Email accepted"
                    }
                ],
                "expected_result": "User logs in successfully."
            }
        ]
    }

    # Validation must raise an error instead of silently accepting invalid data.
    with pytest.raises(ValidationError):
        _TestCaseSuite.model_validate(data)


def test_empty_test_steps():
    # Use an empty step list to test the minimum-length rule.
    data = {
        "requirement_summary": "Registered users can log in.",
        "test_cases": [
            {
                "test_case_id": "TC_001",
                "title": "Login with valid credentials",
                "objective": "Verify successful user login.",
                "test_type": "functional",
                "classification": "positive",
                "priority": "high",
                "steps": [],
                "expected_result": "User logs in successfully."
            }
        ]
    }

    # Validation must reject test cases that contain no executable steps.
    with pytest.raises(ValidationError):
        _TestCaseSuite.model_validate(data)
