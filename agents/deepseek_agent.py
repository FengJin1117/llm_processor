import os
from openai import OpenAI


class DeepSeekAgent:

    def __init__(
        self,
        api_key=None,
        base_url="https://api.deepseek.com",
        model="deepseek-chat",
    ):

        self.api_key = api_key or os.getenv("DEEPSEEK_API_KEY")

        if self.api_key is None:
            raise ValueError("DEEPSEEK_API_KEY not found")

        self.client = OpenAI(
            api_key=self.api_key,
            base_url=base_url,
        )

        self.model = model

    def chat(
        self,
        prompt,
        temperature=0.0,
        max_tokens=1024,
    ):

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            temperature=temperature,
            max_tokens=max_tokens,
        )

        return response.choices[0].message.content