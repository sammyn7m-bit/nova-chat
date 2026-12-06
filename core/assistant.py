from google import genai
from google.genai import types
from core.config import Config

# Keep the active conversation in memory until reset
_chat_history: list[types.Content] = []


def generate_reply(user_message: str) -> str:
    """Send a prompt with history to the AI model and return its response."""
    if not Config.API_KEY:
        raise ValueError("LLM_API_KEY is missing. Please check your .env file.")

    _chat_history.append(
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=user_message)],
        )
    )

    try:
        # Open a fresh client per request to avoid dropped connections on mobile
        with genai.Client(api_key=Config.API_KEY) as client:
            response = client.models.generate_content(
                model=Config.MODEL_NAME,
                contents=_chat_history,
                config=types.GenerateContentConfig(
                    system_instruction=Config.SYSTEM_INSTRUCTION
                ),
            )

        reply_text = response.text or ""
        _chat_history.append(
            types.Content(
                role="model",
                parts=[types.Part.from_text(text=reply_text)],
            )
        )
        return reply_text

    except Exception:
        # Rolls back the user's message if the request fails so history stays clean
        if _chat_history and _chat_history[-1].role == "user":
            _chat_history.pop()
        raise


def clear_history() -> None:
    """Clear the current chat memory."""
    _chat_history.clear()

