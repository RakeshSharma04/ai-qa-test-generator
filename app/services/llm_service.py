
# import os

# from dotenv import load_dotenv
# from langchain_openai import ChatOpenAI

# load_dotenv()


# def get_llm():

#     api_key = os.getenv("OPENAI_API_KEY")

#     if not api_key:
#         raise ValueError(
#             "OPENAI_API_KEY is missing. Check your .env file."
#         )

#     model_name = os.getenv(
#         "OPENAI_MODEL",
#         "gpt-4o-mini"
#     )

#     llm = ChatOpenAI(
#         model=model_name,
#         temperature=0,
#         timeout=60,
#         max_retries=2
#     )

#     return llm


# ChatOllama is the LangChain adapter that sends prompts to Ollama.
from langchain_ollama import ChatOllama


def get_llm():
    # Return a local Gemma chat model configured for predictable, long answers.
    return ChatOllama(
        model="gemma3:4b",  # Selects the 4-billion-parameter Gemma model in Ollama.
        temperature=0,  # Keeps responses focused instead of creative or random.
        num_predict=4096,  # Limits the answer length to at most 4096 predicted tokens.
    )


