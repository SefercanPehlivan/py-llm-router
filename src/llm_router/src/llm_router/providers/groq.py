import json
import urllib.error
import urllib.request

from .base import BaseProvider, LLMResponse, ProviderError, RateLimitError


class GroqProvider(BaseProvider):
    API_URL = "https://api.groq.com/openai/v1/chat/completions"

    @property
    def name(self) -> str:
        return "groq"

    def generate(self, prompt: str) -> LLMResponse:
        payload = json.dumps({
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
        }).encode("utf-8")

        req = urllib.request.Request(
            self.API_URL,
            data=payload,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )

        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                text = data["choices"][0]["message"]["content"]
                return LLMResponse(text=text, provider=self.name, model=self.model)
        except urllib.error.HTTPError as exc:
            if exc.code == 429:
                raise RateLimitError(f"Groq rate limit exceeded: {exc}") from exc
            raise ProviderError(f"Groq HTTP {exc.code}: {exc}") from exc
        except Exception as exc:
            raise ProviderError(f"Groq request failed: {exc}") from exc
