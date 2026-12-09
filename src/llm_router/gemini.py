import json
import urllib.error
import urllib.request

from .base import BaseProvider, LLMResponse, ProviderError, RateLimitError


class GeminiProvider(BaseProvider):
    @property
    def name(self) -> str:
        return "gemini"

    def generate(self, prompt: str) -> LLMResponse:
        url = (
            f"https://generativelanguage.googleapis.com/v1beta/models/"
            f"{self.model}:generateContent?key={self.api_key}"
        )
        payload = json.dumps({
            "contents": [{"parts": [{"text": prompt}]}]
        }).encode("utf-8")

        req = urllib.request.Request(
            url,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                text = data["candidates"][0]["content"]["parts"][0]["text"]
                return LLMResponse(text=text, provider=self.name, model=self.model)
        except urllib.error.HTTPError as exc:
            if exc.code == 429:
                raise RateLimitError(f"Gemini rate limit exceeded: {exc}") from exc
            raise ProviderError(f"Gemini HTTP {exc.code}: {exc}") from exc
        except Exception as exc:
            raise ProviderError(f"Gemini request failed: {exc}") from exc
