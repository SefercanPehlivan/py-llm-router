# py-llm-router

A lightweight, async-ready Python library for routing requests across multiple LLM providers (Gemini, Groq, and more) with automatic rate-limit handling and fallback support.

## Why py-llm-router?
Developers building automation tools and prototypes on free or constrained API tiers frequently hit `429 Too Many Requests` errors or transient provider outages. `py-llm-router` abstracts provider switching behind a single, unified interface.

## Features
- **Automatic Fallback:** Seamlessly switches to the next configured provider on rate limits or timeouts.
- **Modular Providers:** Built-in adapters for Google Gemini and Groq, with an extensible base class for custom providers.
- **Zero Heavy Dependencies:** Lightweight footprint designed for low-resource environments and cloud workers.

## Quick Start

```python
from llm_router import LLMRouter
from llm_router.providers import GeminiProvider, GroqProvider

router = LLMRouter(
    providers=[
        GroqProvider(api_key="YOUR_GROQ_KEY", model="llama-3.3-70b-versatile"),
        GeminiProvider(api_key="YOUR_GEMINI_KEY", model="gemini-2.5-flash"),
    ]
)

response = router.generate("Summarize the key principles of async Python.")
print(response.text)
