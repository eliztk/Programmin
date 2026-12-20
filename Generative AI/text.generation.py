from ollama import generate

response = generate('qwen3-vl:2b', 'Why is the sky blue?')
print(response['response'])