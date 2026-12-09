from typing import List

from .providers.base import BaseProvider, LLMResponse, ProviderError, RateLimitError


class AllProvidersFailedError(Exception):
    """Raised when every configured provider fails."""


class LLMRouter:
    def __init__(self, providers: List[BaseProvider]):
        if not providers:
            raise ValueError("At least one provider must be configured.")
        self.providers = providers

    def generate(self, prompt: str) -> LLMResponse:
        errors = []
        for provider in self.providers:
            try:
                return provider.generate(prompt)
            except (RateLimitError, ProviderError) as exc:
                errors.append(f"{provider.name}: {exc}")
                continue

        error_summary = "; ".join(errors)
        raise AllProvidersFailedError(f"All providers failed: {error_summary}")
