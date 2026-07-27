import os

from groq import Groq


class LLMService:

    def __init__(self):

        api_key = os.getenv("LLM_API_KEY")
        model = os.getenv("LLM_MODEL")

        if not api_key:
            raise ValueError("LLM_API_KEY not found")

        if not model:
            raise ValueError("LLM_MODEL not found")

        self.client = Groq(
            api_key=api_key
        )

        self.model = model

    def generate(self, messages):

        response = self.client.chat.completions.create(

            model=self.model,

            messages=messages,

            temperature=0.3

        )

        return response.choices[0].message.content