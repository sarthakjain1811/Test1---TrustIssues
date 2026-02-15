import openai
import config

class BaseAgent:

    def __init__(self):
        openai.api_key = config.OPENAI_API_KEY

    def call_llm(self, prompt):
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a helpful AI."},
                {"role": "user", "content": prompt}
            ]
        )
        return response["choices"][0]["message"]["content"]
