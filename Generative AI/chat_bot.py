from ollama import chat

messages = [
  {
    'role': 'user',
    'content': 'Why is the sky blue?',
  },
]

response = chat('qwen3-vl:2b', messages=messages)
print(response['message']['content'])