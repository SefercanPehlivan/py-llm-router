import os

from llm_router import LLMRouter
from llm_router.providers import GeminiProvider, GroqProvider


def main():
    router = LLMRouter(
        providers=[
            GroqProvider(
                api_key=os.getenv("GROQ_API_KEY", ""),
                model="llama-3.3-70b-versatile",
            ),
            GeminiProvider(
                api_key=os.getenv("GEMINI_API_KEY", ""),
                model="gemini-2.5-flash",
            ),
        ]
    )

    response = router.generate("Explain Python dataclasses in two sentences.")
    print(f"[{response.provider} / {response.model}]\n{response.text}")


if __name__ == "__main__":
    main()
