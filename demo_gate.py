openai_model = "gpt-4o"

import anthropic
client = anthropic.Anthropic()
resp = client.messages.create(
    model="claude-opus-4-5-20251101",
    temperature=0.7,
    headers={"Authorization": "Bearer abcdef0123456789abcdef0123456789"},
)
