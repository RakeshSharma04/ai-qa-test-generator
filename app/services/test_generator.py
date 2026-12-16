
# Import the model creator used to connect to Ollama.
from app.services.llm_service import get_llm
# Import reusable instructions that tell the model how to generate tests.
from app.services.prompts import TEST_GENERATION_PROMPT
# Import the Pydantic model that validates and shapes the AI response.
from app.services.schemas import TestCaseSuite


def generate_test_cases(requirement: str, count: int = 10):
    # Create the configured local AI model.
    llm = get_llm()

    # Force the model response to match the Pydantic test-case schema.
    structured_llm = llm.with_structured_output(
        TestCaseSuite,
        method="json_schema"
    )

    # Connect the prompt and model to create a simple processing chain.
    generation_chain = TEST_GENERATION_PROMPT | structured_llm

    # Fill prompt variables and start test-case generation.
    result = generation_chain.invoke(
        {
            "requirement": requirement,
            "count": count
        }
    )

    # Return validated result objects for the caller to display.
    return result
