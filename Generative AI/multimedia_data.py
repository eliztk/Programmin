from ollama import chat

path = 'Cats.jpg'

response = chat(
    model='qwen3-vl:2b',
    messages=[
        {
            'role': 'user',
            'content': 'Describe this image and count how many cats are visible.',
            'images': [path],
        }
    ],
)

print(response.message.content)