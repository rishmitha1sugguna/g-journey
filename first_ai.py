from dotenv import load_dotenv

import anthropic

load_dotenv()

client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=300,
    messages=[
        {"role": "user", "content": "Explain what an API is in two sentences."}
    ],
)

print(response.content[0].text)