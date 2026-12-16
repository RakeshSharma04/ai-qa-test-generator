
# Literal restricts a field to a small, explicitly listed set of values.
from typing import Literal

# Pydantic validates data and creates typed objects from dictionaries.
from pydantic import BaseModel, ConfigDict, Field


class TestStep(BaseModel):
    """Represents one step in a test case."""

    model_config = ConfigDict(extra="forbid")  # Reject fields that do not belong to this model.

    step_number: int = Field(ge=1)  # Use a positive integer for the displayed step order.
    action: str = Field(min_length=1)  # Require a useful action instead of an empty string.
    expected_result: str = Field(min_length=1)  # Require a visible, checkable result.


class TestCaseModel(BaseModel):
    """Represents an individual software test case."""

    model_config = ConfigDict(extra="forbid")  # Reject unknown keys to keep AI output predictable.

    test_case_id: str = Field(min_length=1)  # Give every test case a non-empty identifier.
    title: str = Field(min_length=5)  # Prevent a title that is too short to explain the test.
    objective: str = Field(min_length=5)  # Require a meaningful sentence describing the purpose.

    test_type: Literal[
        "functional",
        "security",
        "usability",
        "performance",
        "compatibility"
    ]

    classification: Literal[
        "positive",
        "negative",
        "boundary"
    ]

    priority: Literal[
        "critical",
        "high",
        "medium",
        "low"
    ]

    preconditions: list[str] = Field(default_factory=list)  # Start with no preconditions if none are supplied.

    steps: list[TestStep] = Field(min_length=1)  # Require at least one executable test step.

    expected_result: str = Field(min_length=5)  # Require a meaningful final outcome.

    assumptions: list[str] = Field(default_factory=list)  # Start with an empty assumption list if omitted.


class TestCaseSuite(BaseModel):
    """Represents a complete collection of generated test cases."""

    model_config = ConfigDict(extra="forbid")  # Reject unknown top-level fields produced by the AI.

    requirement_summary: str = Field(min_length=10)  # Require a summary with useful detail.

    test_cases: list[TestCaseModel] = Field(min_length=1)  # Require at least one complete test case.

    coverage_notes: list[str] = Field(default_factory=list)  # Store scenario coverage or leave the list empty.

    open_questions: list[str] = Field(default_factory=list)  # Store unclear requirements or leave the list empty.
