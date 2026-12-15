
from app.services.llm_service import get_llm
from app.services.prompts import TEST_GENERATION_PROMPT
from app.services.schemas import TestCaseSuite


def generate_test_cases(requirement: str, count: int = 10):

    llm = get_llm()

    structured_llm = llm.with_structured_output(
        TestCaseSuite,
        method="json_schema"
    )

    generation_chain = TEST_GENERATION_PROMPT | structured_llm

    result = generation_chain.invoke(
        {
            "requirement": requirement,
            "count": count
        }
    )

    return result
