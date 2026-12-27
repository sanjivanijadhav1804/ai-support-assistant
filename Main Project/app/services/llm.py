import logging
import os
from typing import Optional

from google import genai

logger = logging.getLogger(__name__)


def call_llm(prompt: str, max_tokens: Optional[int] = 500) -> str:

    try:
        logger.info("Calling Gemini LLM with prompt length: %d", len(prompt))
        client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
        if not response or not response.text:
            logger.warning("Gemini returned empty responced")
            return "This AI could not generate a responsel."
        
        logger.info("Gemini LLM call successful")
        return response.text.strip()
    
    except ValueError:
        logger.exception("Validation error with calling LLM")
        raise

    except Exception as e:
        logger.exception("Error calling Gemini LLM")
        raise Exception(F"Faild to get response from LLM: {str(e)}")
    
def call_11_with_system(system_prompt: str, user_prompt:str)-> str:

    if not system_prompt or not user_prompt:
        raise ValueError("System prompt and user prompt cannot the empty")
    
    combined_prompt = (
        "SYSTEM INSTRUCTIONS:/\n"
        f"{system_prompt.strip()}\n\n"
        "USER QUERY:\n"
        f"{user_prompt.strip()}"

    )

    return call_llm(combined_prompt)

        