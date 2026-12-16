# AI QA Test Generator

## What this project does

This project uses a local AI model to turn a software requirement into structured QA test cases.

```text
Requirement text
      |
      v
Prompt and test-case schema
      |
      v
Local Gemma model through Ollama
      |
      v
Validated Python objects
      |
      v
Printed test cases
```

The project currently generates test ideas and test steps; it does not execute them in a browser or test framework.

## Project structure

- `run_generator.py` contains the example login requirement and prints the generated result.
- `app/services/test_generator.py` connects the prompt, AI model, and output schema.
- `app/services/llm_service.py` creates the local Ollama chat model.
- `app/services/prompts.py` defines the QA role and generation rules.
- `app/services/schemas.py` defines and validates the required answer structure.
- `tests/test_schemas.py` verifies Pydantic validation behavior.
- `requirements.txt` lists the Python libraries used by the project.
- `.gitignore` excludes local environments and temporary Python files.

## Requirements

- Windows with Python 3.13 or a compatible Python version.
- Ollama installed and available on `PATH`.
- Enough memory to run the `gemma3:4b` model.
- Internet access only when installing packages or downloading the Ollama model.

## Setup

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the Python dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Install and start the Ollama model:

```powershell
ollama pull gemma3:4b
ollama serve
```

`ollama pull` downloads the model, and `ollama serve` starts the local AI service.

## Run the generator

In a terminal separate from Ollama, run:

```powershell
python run_generator.py
```

The program prints the requirement summary, test details, test steps, coverage notes, and open questions.

## Main libraries

### LangChain Core

`langchain-core` provides prompt templates and pipe operations used to connect prompt output to the model.

### LangChain Ollama

`langchain-ollama` provides `ChatOllama`, the Python adapter for communicating with an Ollama model.

### Pydantic

Pydantic validates AI output and converts dictionaries into typed Python objects.

### pytest

pytest discovers functions beginning with `test_` and reports pass or failure results.

### Ollama

The Ollama Python package supports direct Ollama integration and compatibility.

## How the code works

1. `run_generator.py` stores a login requirement and requests 10 test cases.
2. `generate_test_cases()` calls `get_llm()` to create the configured Ollama model.
3. `with_structured_output()` instructs the model to follow the `TestCaseSuite` Pydantic schema.
4. `TEST_GENERATION_PROMPT` tells the model to act as a Senior Quality Assurance Architect.
5. The chain replaces `{requirement}` and `{count}` with real values, then invokes the model.
6. Pydantic validates the response and rejects unknown fields or invalid values.
7. `run_generator.py` prints the validated result and handles failures with a clear message.

## Pydantic data rules

`TestStep` requires:

- `step_number` as an integer greater than or equal to 1.
- `action` with at least one character.
- `expected_result` with at least one character.

`TestCaseModel` requires:

- A non-empty test-case ID.
- A title and objective with at least five characters.
- An allowed test type, classification, and priority.
- At least one test step.
- A final expected result with at least five characters.

`TestCaseSuite` requires:

- A requirement summary with at least 10 characters.
- At least one test case.
- Optional coverage notes and open questions.
- No fields outside the declared schema.

## Allowed values

Test type values:

- `functional`
- `security`
- `usability`
- `performance`
- `compatibility`

Classification values:

- `positive`
- `negative`
- `boundary`

Priority values:

- `critical`
- `high`
- `medium`
- `low`

## Run tests

Run the complete test suite:

```powershell
python -m pytest
```

Run only the schema tests:

```powershell
python -m pytest tests/test_schemas.py -v
```

## Model settings

The active model configuration is:

```python
model="gemma3:4b"
temperature=0
num_predict=4096
```

`temperature=0` favors predictable answers, and `num_predict=4096` limits the maximum response size.