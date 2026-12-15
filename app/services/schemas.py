
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class TestStep(BaseModel):
    """Represents one step in a test case."""

    model_config = ConfigDict(extra="forbid")

    step_number: int = Field(ge=1)
    action: str = Field(min_length=1)
    expected_result: str = Field(min_length=1)


class TestCaseModel(BaseModel):
    """Represents an individual software test case."""

    model_config = ConfigDict(extra="forbid")

    test_case_id: str = Field(min_length=1)
    title: str = Field(min_length=5)
    objective: str = Field(min_length=5)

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

    preconditions: list[str] = Field(default_factory=list)

    steps: list[TestStep] = Field(min_length=1)

    expected_result: str = Field(min_length=5)

    assumptions: list[str] = Field(default_factory=list)


class TestCaseSuite(BaseModel):
    """Represents a complete collection of generated test cases."""

    model_config = ConfigDict(extra="forbid")

    requirement_summary: str = Field(min_length=10)

    test_cases: list[TestCaseModel] = Field(min_length=1)

    coverage_notes: list[str] = Field(default_factory=list)

    open_questions: list[str] = Field(default_factory=list)
