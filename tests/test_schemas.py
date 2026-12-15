
import pytest
from pydantic import ValidationError

from app.services.schemas import TestCaseSuite


def test_valid_test_case_suite():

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

    result = TestCaseSuite.model_validate(data)

    assert len(result.test_cases) == 1
    assert result.test_cases[0].priority == "high"


def test_invalid_priority():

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

    with pytest.raises(ValidationError):
        TestCaseSuite.model_validate(data)


def test_empty_test_steps():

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

    with pytest.raises(ValidationError):
        TestCaseSuite.model_validate(data)
