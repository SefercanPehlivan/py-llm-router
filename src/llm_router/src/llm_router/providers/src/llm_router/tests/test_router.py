import pytest

from llm_router import AllProvidersFailedError, LLMRouter
from llm_router.providers.base import BaseProvider, LLMResponse, RateLimitError


class FailingProvider(BaseProvider):
    @property
    def name(self) -> str:
        return "failing"

    def generate(self, prompt: str) -> LLMResponse:
        raise RateLimitError("429 Too Many Requests")


class SuccessProvider(BaseProvider):
    @property
    def name(self) -> str:
        return "success"

    def generate(self, prompt: str) -> LLMResponse:
        return LLMResponse(text=f"Echo: {prompt}", provider=self.name, model=self.model)


def test_router_falls_back_on_rate_limit():
    router = LLMRouter(
        providers=[
            FailingProvider(api_key="test", model="m1"),
            SuccessProvider(api_key="test", model="m2"),
        ]
    )
    response = router.generate("hello")
    assert response.provider == "success"
    assert response.text == "Echo: hello"


def test_router_raises_when_all_providers_fail():
    router = LLMRouter(providers=[FailingProvider(api_key="test", model="m1")])
    with pytest.raises(AllProvidersFailedError):
        router.generate("hello")
