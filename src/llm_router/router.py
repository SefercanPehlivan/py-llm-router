from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class LLMResponse:
    text: str
    provider: str
    model: str


class RateLimitError(Exception):
    """Raised when a provider returns HTTP 429 Too Many Requests."""


class ProviderError(Exception):
    """Raised when a provider request fails."""


class BaseProvider(ABC):
    def __init__(self, api_key: str, model: str, timeout: int = 30):
        self.api_key = api_key
        self.model = model
        self.timeout = timeout

    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    def generate(self, prompt: str) -> LLMResponse:
        pass
